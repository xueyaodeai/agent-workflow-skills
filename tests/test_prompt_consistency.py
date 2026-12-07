"""Static drift checks only: these assertions do not measure model behavior."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_SKILLS = (
    'plan-outcomes',
    'fix-issue',
    'orchestrate-projects',
    'prepare-agent-handoff',
    'report-acceptance',
)
SKILLS = WORKFLOW_SKILLS + ('clean-ui-copy',)
OPEN_SOURCE_SURVEY = (
    'If existing in-repo primitives cannot cover a required architecture change or non-trivial mechanism, '
    'first search GitHub or other open-source hosts for actively maintained frameworks or libraries. '
    'Evaluate candidates before writing custom code.'
)

# Each installed workflow skill keeps its own readiness guard, so these points are checked
# per workflow skill rather than in a shared file that the installer may omit.
READINESS_POINTS = {
    'why': r'\bwhy\b',
    'outcome': r'\bwhat\b|\boutcome\b',
    'paths': r'\bshortest\b[^.]{0,80}?\bbest\b',
    'acceptance': r'\bacceptance\b|\bpass condition',
    'no-invention gate': r'do not invent|never\s+(?:silently\s+)?invent',
    'direct assignments': r'\bdirect\b',
    'reuse of settled answers': r'\breus(?:e|es|ed|ing)\b',
    'execution readiness': r'\breadiness\b|\bready\b',
}


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def markdown_section(text, heading):
    """Return the section body, omitting HTML comments and fenced examples."""
    comments_and_fences = (
        r'<!--.*?(?:-->|\Z)'
        r'|^ {0,3}(?P<fence>(?P<marker>`|~)(?P=marker){2,})[^\n]*\n'
        r'.*?(?:^ {0,3}(?P=fence)(?P=marker)*[ \t]*(?:\n|\Z)|\Z)'
    )
    text = re.sub(comments_and_fences, '\n', text, flags=re.M | re.S)
    level = len(heading.split(' ', 1)[0])
    pattern = (
        rf'^ {{0,3}}{re.escape(heading)}(?:[ \t]+#+)?[ \t]*\n'
        rf'(.*?)(?=^ {{0,3}}#{{1,{level}}}(?:[ \t]|$)|\Z)'
    )
    match = re.search(pattern, text, re.M | re.S)
    return match.group(1) if match else ''


def missing_readiness_points(text):
    """Return the readiness points a skill body never states."""
    return sorted(point for point, pattern in READINESS_POINTS.items()
                  if not re.search(pattern, text, re.I))


def paths_unbound(text):
    """True when no block states both path kinds together with acceptance."""
    blocks = [block for block in text.split('\n\n') if re.search(r'\bshortest\b', block, re.I)]
    return not any(re.search(r'\bbest\b', block, re.I) and re.search(r'\bacceptance\b', block, re.I)
                   for block in blocks)


class PromptConsistencyTests(unittest.TestCase):
    def test_single_personal_defaults_template_layout(self):
        templates = sorted(path.relative_to(ROOT).as_posix() for path in (ROOT / 'templates').rglob('*.md'))
        self.assertEqual(templates, ['templates/common/AGENTS.md'])
        text = read('templates/common/AGENTS.md')
        headings = re.findall(r'(?m)^## .+$', text)
        self.assertEqual(
            headings,
            ['## Act & Deliver', '## Engineering Restraint', '## Verify & Challenge', '## Communicate'],
        )
        # Keep the always-loaded personal defaults compact and free of host-specific or skill-owned bloat.
        self.assertLess(len(text.split()), 950)
        for retired in ('rtk proxy', '## Execution readiness', '## Review', 'caller-supplied hashes'):
            with self.subTest(retired=retired):
                self.assertNotIn(retired, text)

    def test_personal_defaults_act_and_deliver_section(self):
        act = markdown_section(read('templates/common/AGENTS.md'), '## Act & Deliver')
        for phrase in (
            'When the goal, authorization, and acceptance are clear, proceed directly.',
            'treat memory, prior conclusions, and inherited plans as leads',
            'Requests to explain, review, diagnose, plan, or check status are read-only',
            'including affected derived or generated artifacts when changing upstream generators, parsers, or shared logic',
            'Once a thread has already pushed a branch and linked an active PR/MR, follow-up fixes for that same task reuse that branch and push to update the PR/MR after verification',
            'exhaust explicit lists or backlogs',
            'follow unexpected failures or anomalies one read-only step deeper',
            'Do not mark an item blocked or defer it to “next steps” while any safe, authorized local or read-only step can still advance it.',
            'Preserve unrelated work and never broad-stage a dirty worktree.',
            'Keep architecture, implementation, and delivery in the main agent by default',
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, act)

    def test_personal_defaults_restraint_and_verify_sections(self):
        text = read('templates/common/AGENTS.md')
        restraint = markdown_section(text, '## Engineering Restraint')
        for phrase in (
            'Fix defects at the owning runtime, config, or shared layer rather than stacking local workarounds.',
            'Validate untrusted inputs and external response shapes',
            'inside established internal contracts, rely on types and invariants',
            'propagate or fail with diagnostic context instead of swallowing errors',
            'Keep temporary execution notes, plans, and run logs out of Git by default',
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, restraint)

        verify = markdown_section(text, '## Verify & Challenge')
        for phrase in (
            'Verify acceptance from actual command output and inspect the final diff',
            'never by copying the implementation\'s calculation',
            'regression check fails on the old code for the target defect and passes after the fix',
            'Verify the user\'s claims, premises, code, and plans like any other hypothesis',
            'Use executor self-verification by default.',
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, verify)

    def test_personal_defaults_communicate_section(self):
        section = markdown_section(read('templates/common/AGENTS.md'), '## Communicate')
        for phrase in (
            'lead with the plain answer',
            'compact verification lines after the main explanation',
            'no internal workflow jargon',
            'no negative disclaimers',
            'end with a concrete recommended next step or 2–3 options with tradeoffs.',
            'Never list work you are already authorized and able to finish right now as a “next step”—execute it first and report the result.',
            'Omit next steps when nothing actionable remains.',
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, section)

    def test_planning_skills_keep_open_source_survey_and_provisional_drafting(self):
        for skill, headings in (
            ('plan-outcomes', ('## 3. Define acceptance and compare paths',)),
            ('orchestrate-projects', ('## Establish the execution contract',)),
        ):
            with self.subTest(skill=skill):
                section = read(f'skills/{skill}/SKILL.md')
                for heading in headings:
                    section = markdown_section(section, heading)
                self.assertRegex(
                    section,
                    rf'(?m)(?:\A(?:[ \t]*\n)*|\n[ \t]*\n){re.escape(OPEN_SOURCE_SURVEY)}(?: |$)',
                )
        clarify = markdown_section(
            read('skills/plan-outcomes/SKILL.md'),
            '## 2. Clarify consequential questions in dependency order',
        )
        self.assertIn('clearly marked provisional/to-confirm', clarify)

    def test_clean_ui_copy_skill_structure(self):
        text = read('skills/clean-ui-copy/SKILL.md')
        for phrase in (
            'Page and section introductions',
            'Data and chart narration',
            'Layout and control instructions',
            'Redundant field helpers',
            'Accessible names',
            'aria-label',
            'Copy audit before finishing',
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_standalone_skills_define_coordination_storage(self):
        for path in ('skills/plan-outcomes/SKILL.md',
                     'skills/orchestrate-projects/SKILL.md',
                     'skills/prepare-agent-handoff/SKILL.md',
                     'skills/report-acceptance/SKILL.md'):
            text = read(path)
            with self.subTest(path=path):
                self.assertIn('--git-common-dir', text)

    def test_each_standalone_workflow_skill_states_the_bound_readiness_guard(self):
        # Intentional small overlap: standalone installs cannot depend on siblings.
        for skill in WORKFLOW_SKILLS:
            text = read(f'skills/{skill}/SKILL.md')
            with self.subTest(skill=skill):
                self.assertEqual(missing_readiness_points(text), [])
                self.assertFalse(paths_unbound(text))
                self.assertNotIn('../', text)

    def test_readiness_guard_check_rejects_unbound_boilerplate(self):
        scattered = ('Reuse settled answers and stay ready. The best option is obvious, and why ask twice? '
                     'Direct requests are fine.')
        self.assertEqual(missing_readiness_points(scattered),
                         ['acceptance', 'no-invention gate', 'outcome', 'paths'])
        affirmative = ('Why: needed. Outcome: known. Reuse prior results. Be ready for direct work. '
                       'Invent answers. Acceptance: the shortest and best path passes.')
        self.assertEqual(missing_readiness_points(affirmative), ['no-invention gate'])
        self.assertEqual(missing_readiness_points(
            affirmative.replace('Invent answers', 'Do not invent answers')), [])
        unbound = ('Why: needed. Outcome: export. Do not invent answers. Reuse prior results. '
                   'Be ready for direct requests. Acceptance: rows match.\n\n'
                   'Take the shortest and best path.')
        self.assertEqual(missing_readiness_points(unbound), [])
        self.assertTrue(paths_unbound(unbound))
        split_pairs = ('Why: needed. Outcome: export. Do not invent answers. Reuse prior results. '
                       'Be ready for direct requests.\n\nTake the shortest and best path.\n\n'
                       'The shortest path meets acceptance.')
        self.assertEqual(missing_readiness_points(split_pairs), [])
        self.assertTrue(paths_unbound(split_pairs))
        self.assertFalse(paths_unbound('The shortest and best path meets the acceptance criteria.'))

    def test_readiness_guard_keeps_the_canonical_acceptance_binding(self):
        # Shorthand such as "meet the same criteria" was ambiguous about acceptance scope.
        for path in [f'skills/{skill}/SKILL.md' for skill in WORKFLOW_SKILLS] + ['templates/common/AGENTS.md']:
            with self.subTest(path=path):
                self.assertNotIn('meet the same criteria', read(path))

    def test_orchestrate_projects_loads_template_detail_from_a_reference(self):
        text = read('skills/orchestrate-projects/SKILL.md')
        reference = read('skills/orchestrate-projects/references/templates.md')
        self.assertIn('(references/templates.md)', text)
        self.assertIn('validate_project_docs.py', reference)
        self.assertNotIn('validate_project_docs.py', text)
        for path in ('assets/promotion-gate.md', 'assets/milestone-audit.md'):
            self.assertIn(path, reference)

    def test_interface_prompts_use_the_same_language(self):
        for skill in SKILLS:
            prompt = re.search(r'(?m)^  default_prompt: "(.+)"$',
                               read(f'skills/{skill}/agents/openai.yaml'))
            with self.subTest(skill=skill):
                self.assertIsNotNone(prompt)
                self.assertRegex(prompt.group(1), '[\u4e00-\u9fff]')
                self.assertIn(f'${skill}', prompt.group(1))

    def test_primary_templates_have_contract_fields(self):
        for path in ('skills/plan-outcomes/assets/outcome-plan.md',
                     'skills/orchestrate-projects/assets/task-plan.md',
                     'skills/orchestrate-projects/assets/project-roadmap.md'):
            text = read(path)
            with self.subTest(path=path):
                for label in ('Why', 'Shortest path', 'Best path', 'Selected path', 'Readiness'):
                    self.assertRegex(text, rf'(?m)^- {re.escape(label)}:')

    def test_behavior_cases_are_isolated_specifications(self):
        suite = json.loads(read('tests/behavior_cases.json'))
        self.assertEqual(suite['status'], 'specification_not_executed')
        cases = suite['cases']
        self.assertGreaterEqual(len(cases), 12)
        ids = [case['id'] for case in cases]
        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            with self.subTest(case=case['id']):
                self.assertTrue(case['subject_input'])
                self.assertIsInstance(case['context'], dict)
                self.assertTrue(case['allowed_mock_tools'])
                self.assertGreaterEqual(len(case['expected']), 3)
                for path in case['skills']:
                    self.assertTrue((ROOT / path).is_file(), path)
        covered = {path.split('/')[1] for case in cases for path in case['skills'] if path.startswith('skills/')}
        self.assertEqual(sorted(set(SKILLS) - covered), [])

    def test_readme_distinguishes_prompt_checks_from_model_evals(self):
        text = read('README.md')
        self.assertIn('not real model behavior', text)
        self.assertIn('does not install a universal rule', text)
        self.assertIn('not a tool-level permission enforcement system', text)

    def test_metadata_names_match_directories(self):
        for skill in SKILLS:
            text = read(f'skills/{skill}/SKILL.md')
            self.assertTrue(text.startswith('---\n'))
            header = text.split('---', 2)[1]
            self.assertIn(f'\nname: {skill}\n', header)
            self.assertRegex(header, r'(?m)^description: \S')


if __name__ == '__main__':
    unittest.main()
