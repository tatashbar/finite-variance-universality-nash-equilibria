#include <iostream>
#include <limits>
#include <cfenv>
#include <cmath>
#include <cfloat>
#include <omp.h>
#include <vector>
extern "C" const char *mpfr_get_version();
int main(){
    std::cout << "MPFR " << mpfr_get_version() << "\n";
    std::cout << "mpfr.h available " << 
#if __has_include(<mpfr.h>)
    "yes"
#else
    "no (upstream LP64 declarations)"
#endif
    << "\n";
    std::cout << "binary64 mantissa bits " << DBL_MANT_DIG << "\nlong double mantissa bits " << LDBL_MANT_DIG << "\nFLT_EVAL_METHOD " << FLT_EVAL_METHOD << "\n";
    int passed=0, threads=0;
    #pragma omp parallel reduction(+:passed,threads)
    {
        volatile double eps=std::numeric_limits<double>::denorm_min(), one=1., norm=std::numeric_limits<double>::min(), two=2.;
        bool ok=std::fegetround()==FE_TONEAREST && norm/two>0 && eps+eps>eps && std::sqrt(two)==0x1.6a09e667f3bcdp+0 && one+0x1p-53==one;
        threads++;
        if(ok)passed++;
    }
    std::cout << "rounding, denormal and sqrt(2) spot checks passed on " <<passed << " of " << threads << " threads\n";
    return !(passed==threads && threads>=1 && DBL_MANT_DIG==53 && LDBL_MANT_DIG>=64 && std::numeric_limits<double>::is_iec559 && FLT_EVAL_METHOD==0);
}
