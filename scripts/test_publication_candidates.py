import unittest
from publication_candidates import existing_publications, render

HOME = '''{{< text-section title="論文・発表" sectionId="publications" >}}
- [kNNBE: Example](https://example.org/paper)
- [Japanese title](https://doi.org/10.1234/ABC)
{{< /text-section >}}'''


def work(title, doi=None, wid='W1'):
    return {'id': 'https://openalex.org/' + wid, 'display_name': title,
            'doi': doi, 'publication_year': 2025, 'authorships': [], 'primary_location': None}


class CandidateTests(unittest.TestCase):
    def test_duplicate_normalization_and_ignore(self):
        works = [work('k NNBE: Example'), work('Different title', 'https://doi.org/10.1234/abc', 'W2'), work('Ignored', None, 'W3')]
        self.assertIsNone(render(works, HOME, {'openalex_ids': ['W3']}, lambda _: self.fail('unexpected Crossref lookup')))

    def test_candidate_and_crossref(self):
        result = render([work('New work', 'https://doi.org/10.1234/new')], HOME, {}, lambda _: {'message': {'title': ['Crossref title'], 'author': [{'given': 'A', 'family': 'B'}]}})
        self.assertIn('New work', result)
        self.assertIn('Crossref title', result)
        self.assertIn('A B', result)

    def test_invalid_source_fails_closed(self):
        with self.assertRaises(ValueError):
            existing_publications('no publications')


if __name__ == '__main__':
    unittest.main()
