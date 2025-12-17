sPV = input( "Enter the starting principle: " )
sR = input( "Enter the annual interest rate: " )
sM = input( "How many times per year is the interest compounded? " )
sT = input( "For how many years will the account earn interest? " )
f = float
i = int
sFV = i(sPV) * (1 + (f(sR) / 100) / i(sM)) ** (i(sM) * i(sT))

print( "At the end of 2 years you will have $", format(sFV, "0,.2f"))

"when running the code originally, I kept getting 1347.35, but then realized I had st and sm flipped because I was using the variables in the order displayed in the first page instead of the order of the sample output 10/10"
"I was stuck figuring out how to put the dollar sign closer to the answer but then realized i need to put 1 in the format 10/11"