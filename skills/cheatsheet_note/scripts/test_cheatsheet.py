"""Regression checks for bilingual concepts, formulas, and legacy input."""
import unittest,json,tempfile
from pathlib import Path
from copy import deepcopy
from docx import Document
from build_cheatsheet import read_data,build,write_answer
from check_cheatsheet import check
from restyle_titles import restyle
DATA={'title':'Exam Reference','sections':{'C':'Concepts','F':'Formula Bank'},'layout':{'front':{'font':6,'line':6.3},'back':{'font':4.5,'line':4.7}},'items':[{'id':'C1','kind':'concept','side':'front','section':'C','title':'Crossover','zh':'重组父代已有成分，后代未必更优。','en':['Crossover recombines existing parental components.','An offspring may be better or worse than its parents.','Position-preserving crossover cannot introduce an allele absent at that position.']},{'id':'F1','kind':'formula','side':'back','section':'F','title':'Selection Probability','answer':'[[F:selection]]; fitness values must be nonnegative and their total positive.'}],'formulas':{'selection':{'runs':[{'text':'p'},{'text':'i','subscript':True},{'text':' = f'},{'text':'i','subscript':True},{'text':' / sum(f)'}],'plain_text':'pi = fi / sum(f)'}}}
class Contract(unittest.TestCase):
 def setUp(self):self.t=tempfile.TemporaryDirectory();self.r=Path(self.t.name)
 def tearDown(self):self.t.cleanup()
 def load(self,d):p=self.r/'data.json';p.write_text(json.dumps(d,ensure_ascii=False));return read_data(p)
 def test_concept_formula_and_layout(self):
  d=self.load(DATA);out=self.r/'result.docx';build(d,out,columns=4);doc=Document(out)
  c=next(p for p in doc.paragraphs if p.text.startswith('C1 '));self.assertEqual(c.text,'C1 Crossover — '+DATA['items'][0]['zh']+'\n'+' '.join(DATA['items'][0]['en']));self.assertNotIn(' A: ',c.text)
  heading=next(p for p in doc.paragraphs if p.text=='Formula Bank');self.assertTrue(heading.paragraph_format.page_break_before)
  formula=next(p for p in doc.paragraphs if p.text.startswith('F1 '));self.assertIn('pi = fi / sum(f)',formula.text);self.assertEqual(formula.runs[0].font.size.pt,4.5)
  self.assertTrue(check(d,out)['word_content_and_styles_verified']);before=[p.text for p in doc.paragraphs];restyle(out);self.assertEqual([p.text for p in Document(out).paragraphs],before);check(d,out)
  # The checker must catch a missing English sentence, even when layout is intact.
  for r in c.runs:
   if 'An offspring' in r.text:r.text=r.text.replace('An offspring may be better or worse than its parents.','')
  doc.save(out)
  with self.assertRaises(AssertionError):check(d,out)
 def test_missing_english_rejected(self):
  d=deepcopy(DATA);d['items'][0]['en']=['Crossover recombines parents.']
  with self.assertRaisesRegex(AssertionError,'English|English sentences|sentences|en'):self.load(d)
 def test_question_heading_rejected(self):
  d=deepcopy(DATA);d['items'][0]['title']='What does crossover do?'
  with self.assertRaisesRegex(AssertionError,'question|concept|Concept'):self.load(d)
 def test_unreferenced_formula_rejected(self):
  d={'title':'Old Sheet','sections':{'C':'Concepts'},'items':[{'id':'1','section':'C','question':'Meaning?','answer':'Definition.'}],'formulas':DATA['formulas']}
  with self.assertRaisesRegex(AssertionError,'Unreferenced|unreferenced'):self.load(d)
 def test_legacy_qa_supported(self):
  d={'title':'Old Sheet','sections':{'C':'Concepts'},'items':[{'id':'1','section':'C','question':'Meaning?','answer':'Definition.'}]};d=self.load(d);out=self.r/'legacy.docx';build(d,out);self.assertIn('1 Meaning? A: Definition.',[p.text for p in Document(out).paragraphs]);check(d,out)
 def test_two_sentences_supported(self):
  d=deepcopy(DATA);d['items'][0]['en']=d['items'][0]['en'][:2]
  self.load(d)
 def test_front_after_back_rejected(self):
  d=deepcopy(DATA);d['items'].reverse()
  with self.assertRaisesRegex(AssertionError,'Front items'):self.load(d)
 def test_legacy_answer_helper(self):
  doc=Document();p=doc.add_paragraph();write_answer(p,{'answer':'Unchanged helper text.'},{},6)
  self.assertEqual(p.text,'Unchanged helper text.')
if __name__=='__main__':unittest.main()
