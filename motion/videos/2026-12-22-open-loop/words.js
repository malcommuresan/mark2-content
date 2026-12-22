// [word, start, end] from ElevenLabs
export default `You|.08|.16 can't|.24|.48 start|.56|.96 because|1.04|1.28 you|1.4|1.52 think|1.64|1.76 you|1.84|1.92 have|2|2.08 to|2.2|2.32 finish.|2.56|3.28
A|3.32|3.36 psychologist|3.48|4.08 proved|4.2|4.32 the|4.4|4.48 opposite...|4.56|5.28 with|5.36|5.44 waiters.|5.52|6.48
They|6.56|6.64 remembered|6.72|7.28 every|7.52|7.76 unpaid|7.84|8.16 order.|8.24|9.04 Bill|9.16|9.28 paid?|9.44|10 Gone.|10.04|10.88
In|10.92|10.96 the|11.04|11.12 lab,|11.28|11.76 unfinished|11.84|12.4 tasks|12.6|12.8 were|12.88|12.96 recalled|13.08|13.44 almost|13.64|13.84 twice|13.92|14.24 as|14.28|14.32 often.|14.4|15.28
Your|15.36|15.44 brain|15.68|15.92 hates|16.05|16.32 open|16.4|16.64 loops.|16.72|17.52 So|17.6|17.68 start|17.76|18 badly.|18.16|18.88 Two|18.96|19.04 minutes.|19.12|20.08
MARK|20.16|20.4 II|20.48|20.72 turns|20.8|21.12 goals|21.32|21.52 into|21.6|21.84 daily|22|22.16 missions,|22.24|22.88 with|23|23.12 XP|23.2|23.68 and|23.76|23.84 levels,|23.92|24.56 so|24.64|24.72 a|24.76|24.8 loop|24.88|25.2 always|25.28|25.6 pulls|25.68|25.84 you|25.92|26 back.|26.16|26.8
Open|26.88|27.12 the|27.16|27.2 loop...|27.28|27.92 or|28.04|28.16 wait|28.32|28.56 forever|28.68|28.96 for|29.04|29.12 the|29.2|29.28 mood.|29.32|30.16 That's|30.28|30.48 why|30.56|30.64 I|30.72|30.8 built...|30.88|31.6 MARK|31.68|31.92 II.|32|32.56`
  .split(/\s+/).map(x => { const [t, s, e] = x.split('|'); return { t, s: +s, e: +e }; });
