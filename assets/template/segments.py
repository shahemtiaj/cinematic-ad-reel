"""The edit list: which pieces of the raw takes are used, in order, and the words spoken in each piece."""
# (raw clip, in, out, label) in seconds of the raw clip. Leave 0.1-0.2 s of air before the first and after the last word.
SEG=[
 ('a',1.62,3.80,'hook'),
 ('a',92.24,96.66,'offer'),
 ('a',120.00,123.30,'cta'),
]
# label -> the words exactly as spoken. "Shown=spoken" when the word is Latin or a digit on screen: AI=এআই, ২৬টি=ছাব্বিশটি
TEXT={
 'hook':'আগামী দিনের AI=এআই Engineer=ইঞ্জিনিয়ার হতে চান',
 'offer':'তাই আমরা নিয়ে এসেছি AI=এআই Engineering=ইঞ্জিনিয়ারিং Program=প্রোগ্রাম',
 'cta':'আজই ভর্তি হন',
}
