using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

namespace AlgCh3
{
    public class BigO
    {

        public bool unique(List<int> list)
        {
            for (int i = 0; i < list.Count; i++) 
            {
                for (int j = 0; j < list.Count; j++)
                {
                    if (list[i] == list[j])
                        return false;
                }
            }
            return true;
        }
        //Time complexity = Big O(n^2)

        public bool unique2(List<int> list)
        {
            List<int> temp = list.Sort();

            for(int i = 1;i<list.Count;i++)
            {
                if (list[i-1] == list[i])
                    return false;

            }
            return true;
        }

        //Time complexity = O(n logn)
    }
}
