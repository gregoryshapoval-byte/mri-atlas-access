import unittest
from manage import approve

class Registry(unittest.TestCase):
    def test_approval(self):
        initial='MRIATLAS-1\n'
        one=approve(initial,'abcd-'*7+'abcd')
        self.assertEqual(one,initial+'ABCD'*8+'\n')
        self.assertEqual(approve(one,'ABCD'*8),one)
        self.assertEqual(approve(one,'F'*32),one+'F'*32+'\n')
        for bad in ['abc', 'G'*32, '0'*31, '0'*33, 'F'*16+'\n'+'F'*16]:
            with self.assertRaises(ValueError):
                approve(one,bad)

if __name__=='__main__': unittest.main()
