"""Static drift checks only: these assertions do not measure model behavior."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    'plan-outcomes',
    'fix-issue',
    'orchestrate-projects',
    'prepare-agent-handoff',
    'clean-ui-copy',
)
OPEN_SOURCE_SURVEY = (
    'If existing in-repo primitives cannot cover a required architecture change or non-trivial mechanism, '
    'first search GitHub or other open-source hosts for actively maintained frameworks or libraries. '
    'Evaluate candidates before writing custom code.'
)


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
        self.assertLess(len(text.split()), 950)
        for retired in ('rtk proxy', '## Execution readiness', '## Review', 'caller-supplied hashes'):
            with self.subTest(retired=retired):
                self.assertNotIn(retired, text)

    def test_personal_defaults_core_contracts(self):
        text = read('templates/common/AGENTS.md')
        act = markdown_section(text, '## Act & Deliver')
        for phrase in (
            'When the goal, authorization, and acceptance are clear, proceed directly.',
            'Requests to explain, review, diagnose, plan, or check status are read-only',
            'including affected derived or generated artifacts when changing upstream generators, parsers, or shared logic',
            'Once a thread has already pushed a branch and linked an active PR/MR, follow-up fixes for that same task reuse that branch and push to update the PR/MR after verification',
            'exhaust explicit lists or backlogs',
            'switch to another in-scope approach and keep going',
            'check with the user before substituting a different or reduced outcome',
            'Do not mark an item blocked or defer it to “next steps” while any safe, authorized local or read-only step can still advance it.',
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, act)

        restraint = markdown_section(text, '## Engineering Restraint')
        self.assertIn('Fix defects at the owning runtime, config, or shared layer', restraint)
        self.assertIn('propagate or fail with diagnostic context instead of swallowing errors', restraint)
        self.assertIn('prefer conservative fallback or a documented known limit', restraint)

        verify = markdown_section(text, '## Verify & Challenge')
        self.assertIn('regression check fails on the old code for the target defect and passes after the fix', verify)
        self.assertIn("Verify the user's claims, premises, code, and plans like any other hypothesis", verify)
        self.assertIn('apply the same scrutiny to reviewer or delegate findings', verify)
        self.assertIn('Cap independent review at 1 initial pass plus at most 1 targeted recheck by default', verify)

        comm = markdown_section(text, '## Communicate')
        self.assertIn('omit internal troubleshooting, deliberations, or details the user would not intend to share', comm)
        self.assertIn('Never list work you are already authorized and able to finish right now as a “next step”', comm)
        self.assertIn('Omit next steps when a plain answer finishes the request.', comm)

    def test_skill_directories_match_expected_set_and_stay_compact(self):
        actual = sorted(p.name for p in (ROOT / 'skills').iterdir() if p.is_dir())
        self.assertEqual(actual, sorted(SKILLS))
        for skill in SKILLS:
            body = read(f'skills/{skill}/SKILL.md')
            with self.subTest(skill=skill):
                self.assertNotIn('../', body)
                self.assertLess(len(body.split()), 800)

    def test_planning_and_orchestration_keep_open_source_survey(self):
        for skill, heading in (
            ('plan-outcomes', '## 3. Define acceptance and select the approach'),
            ('orchestrate-projects', '## 2. Establish and advance the plan'),
        ):
            with self.subTest(skill=skill):
                section = markdown_section(read(f'skills/{skill}/SKILL.md'), heading)
                self.assertIn(OPEN_SOURCE_SURVEY, section)

        clarify = markdown_section(
            read('skills/plan-outcomes/SKILL.md'),
            '## 2. Clarify in dependency order',
        )
        self.assertIn('provisional/to-confirm', clarify)

    def test_fix_issue_keeps_isolation_and_oracle_guards(self):
        text = read('skills/fix-issue/SKILL.md')
        for phrase in (
            'Set aside solution-only text, proposed patches, and guessed root causes',
            'git worktree add',
            'never `stash`, `checkout`, or `reset`',
            'Never implement a speculative fix without a runtime or static reproduction',
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_orchestrate_projects_references_and_git_delivery_alignment(self):
        skill_dir = ROOT / 'skills/orchestrate-projects'
        refs = sorted(p.name for p in (skill_dir / 'references').glob('*.md'))
        self.assertEqual(refs, ['git-delivery.md', 'independent-review.md', 'writing-records.md'])
        assets = sorted(p.name for p in (skill_dir / 'assets').glob('*.md'))
        self.assertEqual(assets, ['project-roadmap.md', 'task-plan.md'])
        git_ref = read('skills/orchestrate-projects/references/git-delivery.md')
        self.assertIn('reuse the same branch and push to update the PR/MR', git_ref)
        review_ref = read('skills/orchestrate-projects/references/independent-review.md')
        self.assertIn('default 2-round budget', review_ref)
        self.assertIn('CONDITIONAL GO', review_ref)
        self.assertIn('do not reverse-engineer low-probability synthetic counterexamples', review_ref)
        orch_skill = read('skills/orchestrate-projects/SKILL.md')
        self.assertIn('surface key findings, blockers, or direction changes while the user can still weigh in', orch_skill)
        handoff_skill = read('skills/prepare-agent-handoff/SKILL.md')
        self.assertIn('internal troubleshooting or deliberations meant only for the sender', handoff_skill)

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

    def test_coordination_skills_define_out_of_git_storage(self):
        for path in (
            'skills/plan-outcomes/SKILL.md',
            'skills/orchestrate-projects/SKILL.md',
            'skills/prepare-agent-handoff/SKILL.md',
        ):
            with self.subTest(path=path):
                self.assertIn('--git-common-dir', read(path))

    def test_interface_prompts_use_chinese_and_skill_handle(self):
        for skill in SKILLS:
            prompt = re.search(
                r'(?m)^  default_prompt: "(.+)"$',
                read(f'skills/{skill}/agents/openai.yaml'),
            )
            with self.subTest(skill=skill):
                self.assertIsNotNone(prompt)
                self.assertRegex(prompt.group(1), '[\u4e00-\u9fff]')
                self.assertIn(f'${skill}', prompt.group(1))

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
