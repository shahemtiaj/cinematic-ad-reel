"""Edit list of the offer ad example (one raw take)."""
# (raw clip, in, out, label) in seconds of the raw clip. Leave 0.1-0.2 s of air before the first and after the last word.
SEG=[
 ('a',7.90,9.92,'hook'),
 ('a',9.92,12.10,'ready'),
 ('a',14.76,16.28,'offer'),
 ('a',16.28,19.40,'disc'),
 ('a',23.20,25.22,'agent'),
 ('a',25.22,26.90,'agentic'),
 ('a',26.98,28.78,'mkt'),
 ('a',28.86,30.32,'wp'),
 ('a',33.64,35.52,'cyber'),
 ('a',39.32,41.46,'wpsec'),
 ('a',41.46,43.68,'all'),
 ('a',48.54,51.42,'sup'),
 ('a',57.06,60.36,'learn'),
 ('a',60.36,63.56,'cta'),
]
# label -> the words exactly as spoken. "Shown=spoken" when the word is Latin or a digit on screen: AI=এআই, ২৬টি=ছাব্বিশটি
TEXT={
 'hook':'নতুন বছরে নতুন স্কিল',
 'ready':'আপনি কি প্রস্তুত নিজেকে Upgrade=আপগ্রেড করতে',
 'offer':'Year=ইয়ার End=এন্ড Offer=অফার চলছে',
 'disc':'YourBrand=ইয়োরব্র্যান্ডের সকল কোর্সে পাচ্ছেন 25%=পঁচিশ Percent=পার্সেন্ট Discount=ডিসকাউন্ট',
 'agent':'AI=এআই Agent=এজেন্ট and=অ্যান্ড Automation=অটোমেশন',
 'agentic':'Agentic=এজেন্টিক AI=এআই Engineering=ইঞ্জিনিয়ারিং',
 'mkt':'AI=এআই Driven=ড্রিভেন Digital=ডিজিটাল Marketing=মার্কেটিং',
 'wp':'WordPress=ওয়ার্ডপ্রেস and=অ্যান্ড Ecommerce=ইকমার্স',
 'cyber':'Cyber=সাইবার Security=সিকিউরিটি and=অ্যান্ড Ethical=ইথিক্যাল Hacking=হ্যাকিং',
 'wpsec':'এবং WordPress=ওয়ার্ডপ্রেস Security=সিকিউরিটি সহ',
 'all':'সকল কোর্সে থাকছে এই Discount=ডিসকাউন্ট',
 'sup':'সাথে থাকছে ২৪=চব্বিশ ঘণ্টার Live=লাইভ Support=সাপোর্ট',
 'learn':'নতুন বছরে শিখুন Trendy=ট্রেন্ডি ও Demanding=ডিমান্ডিং স্কিল',
 'cta':'তাই দেরি না করে আজই Admission=এডমিশন নিন YourBrand=ইয়োরব্র্যান্ডে',
}
