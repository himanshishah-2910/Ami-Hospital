# All words on the site live here: ("English", "ગુજરાતી")
TEL = '+918238692783'
SHOW = '+91 82386 92783'
WA = '918238692783'
MAP = 'https://maps.google.com/maps?cid=1133643130659844202'
RATING, COUNT, ASOF = '4.9', '527', ('December 2026', 'ડિસેમ્બર 2026')

NAV = [('index', ('Home', 'હોમ')), ('services', ('Our services', 'અમારી સેવાઓ')), ('gallery', ('Gallery', 'ગેલેરી')), ('contact', ('Reviews and contact', 'રિવ્યૂ અને સંપર્ક'))]

# HI: groups shown in the highlighted colour
HI = {'Endoscopy', 'Cosmetic surgery'}
# Each doctor: main = highlighted groups of treatment, probs = everyday problems seen in OPD.
# An item is (name, one line about it). Names listed in SURG_OF also open the surgery details.
DOCTORS = [
 dict(id='ketul', tab='surgery', name=('Dr. Ketul Shah', 'ડૉ. કેતુલ શાહ'), role=('General Surgeon', 'જનરલ સર્જન'), dept=('General surgery', 'જનરલ સર્જરી'), opd=[(660, 810), (1110, 1200)],
  short=('Laparoscopic, laser and kidney stone surgery, endoscopy', 'લેપ્રોસ્કોપિક, લેસર અને પથરીની સર્જરી, એન્ડોસ્કોપી'),
  intro=('Complete surgical care in one place: the check-up, the reports, the operation and the dressing afterwards. Not every visit ends in an operation.', 'તપાસ, રિપોર્ટ, ઓપરેશન અને પછીનું ડ્રેસિંગ, સર્જરીની પૂરી સારવાર એક જ જગ્યાએ. દરેક મુલાકાતમાં ઓપરેશન જરૂરી નથી હોતું.'),
  main=[
   (('Laparoscopic surgery', 'લેપ્રોસ્કોપિક સર્જરી'), [
    (('Hernia', 'હર્નિયા (સારણગાંઠ)'), ('A bulge in the groin or belly that grows when you cough or stand. eTEP surgery.', 'ખાંસી ખાતાં કે ઊભા રહેતાં વધતો જાંઘ કે પેટનો ઉપસેલો ભાગ. eTEP સર્જરી.')),
    (('Gall bladder stone', 'પિત્તાશયની પથરી'), ('Pain in the upper right belly, often after oily food.', 'પેટના ઉપરના જમણા ભાગમાં દુખાવો, ખાસ કરીને તેલવાળું ખાધા પછી.')),
    (('Appendix', 'એપેન્ડિક્સ'), ('Pain that settles low on the right side. Come the same day.', 'પેટમાં જમણી બાજુ નીચે થતો દુખાવો. તે જ દિવસે બતાવો.'))]),
   (('Laser surgery', 'લેસર સર્જરી'), [
    (('Piles', 'હરસ (પાઇલ્સ)'), ('Bleeding, itching or a lump while passing stool. Medicine or laser.', 'મળ સાથે લોહી, ખંજવાળ કે મસા. દવા અથવા લેસર સારવાર.')),
    (('Fissure', 'ફિશર (ચીરા)'), ('Sharp, burning pain during and after passing stool.', 'મળ ત્યાગ વખતે અને પછી તીવ્ર બળતરા અને દુખાવો.')),
    (('Fistula', 'ભગંદર (ફિસ્ટુલા)'), ('Pus or a wet spot near the anus that keeps coming back.', 'ગુદા પાસે વારંવાર પરુ કે ભીનાશ થવી.'))]),
   (('Kidney stone and prostate', 'કિડનીની પથરી અને પ્રોસ્ટેટ'), [
    (('Kidney stone laser (RIRS)', 'કિડનીની પથરીની લેસર સર્જરી (RIRS)'), ('Laser breaks the stone inside the kidney, with no cut on the body.', 'શરીર પર કાપા વગર, કિડનીની અંદર લેસરથી પથરી તોડાય છે.')),
    (('Large kidney stone (PCNL)', 'કિડનીની મોટી પથરી (PCNL)'), ('For bigger stones, through one small opening in the back.', 'મોટી પથરી માટે, પીઠમાં એક નાના કાણા દ્વારા.')),
    (('Ureteric stone laser (URS)', 'મૂત્રનળીની પથરીની લેસર સર્જરી (URS)'), ('The stone is reached through the urinary passage, with no cut on the body.', 'શરીર પર કાપા વગર, પેશાબના માર્ગે પથરી સુધી પહોંચાય છે.')),
    (('Prostate surgery (TURP)', 'પ્રોસ્ટેટ સર્જરી (TURP)'), ('For weak flow and getting up often at night.', 'પેશાબની ધાર ધીમી હોય કે રાત્રે વારંવાર ઊઠવું પડે ત્યારે.'))]),
   (('Endoscopy', 'એન્ડોસ્કોપી'), [
    (('Upper GI endoscopy', 'અપર GI એન્ડોસ્કોપી'), ('A camera test of the food pipe and stomach, for acidity, pain or trouble swallowing.', 'અન્નનળી અને હોજરીની કેમેરા તપાસ. એસિડિટી, દુખાવો કે ગળવામાં તકલીફ માટે.')),
    (('Lower GI endoscopy (colonoscopy)', 'લોઅર GI એન્ડોસ્કોપી (કોલોનોસ્કોપી)'), ('A camera test of the large intestine, for bleeding or a lasting change in bowel habits.', 'મોટા આંતરડાની કેમેરા તપાસ. લોહી પડવું કે મળની આદતમાં લાંબા સમયથી ફેરફાર માટે.'))]),
  ],
  probs=[
   (('Stomach pain', 'પેટનો દુખાવો'), ('Sudden, severe or repeated pain should be examined.', 'અચાનક, સખત કે વારંવાર થતા દુખાવાની તપાસ કરાવો.')),
   (('Lumps and cysts', 'ગાંઠ અને રસોળી'), ('Any new lump under the skin should be checked, even if painless.', 'ચામડી નીચેની નવી ગાંઠ દુખતી ન હોય તો પણ તપાસ કરાવો.')),
   (('Abscess and boils', 'ગૂમડાં અને પરુ'), ('Painful, hot swelling with pus that may need draining.', 'પરુ ભરેલો દુખતો સોજો, જેને ખોલીને સાફ કરવો પડે.')),
   (('Cuts, wounds and stitches', 'ઘા અને ટાંકા'), ('Cleaning, stitches and regular dressing.', 'ઘા સાફ કરવો, ટાંકા અને નિયમિત ડ્રેસિંગ.')),
   (('Burns', 'દાઝવું'), ('Cool the burn with running water and come for dressing.', 'દાઝેલા ભાગ પર વહેતું પાણી નાખો અને ડ્રેસિંગ માટે આવો.')),
   (('Diabetic foot', 'ડાયાબિટીક ફૂટ'), ('Early care for a foot wound that is slow to heal.', 'પગનો ઘા રુઝાવામાં વાર લાગે તો વહેલી સારવાર.')),
   (('Breast lump check', 'સ્તનની ગાંઠની તપાસ'), ('Examination and advice on the next test, in privacy.', 'પ્રાઇવસી સાથે તપાસ અને આગળના ટેસ્ટ અંગે સલાહ.')),
   (('Hydrocele', 'હાઇડ્રોસીલ (વધરાવળ)'), ('Swelling around the testicle, usually painless.', 'વૃષણની આસપાસ થતો સોજો, મોટે ભાગે દુખાવા વગર.')),
   (('Burning or blocked urine', 'પેશાબમાં બળતરા કે અટકવું'), ('Common with infection, stones or the prostate. If no urine passes, come at once.', 'ચેપ, પથરી કે પ્રોસ્ટેટમાં થાય. પેશાબ બિલકુલ ન થાય તો તરત આવો.')),
   (('Constipation with bleeding', 'કબજિયાત સાથે લોહી'), ('Do not assume it is piles. Get it checked.', 'હરસ જ છે એમ ન માનો, તપાસ કરાવો.')),
   (('Corns and ingrown nail', 'કણી અને અંદર વધતો નખ'), ('Small procedures that make walking comfortable again.', 'નાની સારવારથી ચાલવામાં રાહત.')),
   (('Swelling in the neck', 'ગળામાં સોજો'), ('Can be a gland or the thyroid. An examination shows which.', 'ગાંઠ કે થાઇરોઇડ હોઈ શકે. તપાસથી ખબર પડે.'))]),
 dict(id='setul', tab='ortho', name=('Dr. Setul Shah', 'ડૉ. સેતુલ શાહ'), role=('Orthopedic Surgeon', 'ઓર્થોપેડિક સર્જન'), dept=('Orthopedics', 'ઓર્થોપેડિક'), opd=[(750, 840), (1170, 1260)],
  short=('Fracture, knee and hip replacement, arthroscopy, spine', 'ફ્રેક્ચર, ઘૂંટણ અને થાપાનો સાંધો, આર્થ્રોસ્કોપી, કરોડરજ્જુ'),
  intro=('For bones, joints, muscles and the spine, from a fresh fracture to knee pain that has troubled you for years.', 'હાડકાં, સાંધા, સ્નાયુ અને કરોડરજ્જુ માટે, તાજા ફ્રેક્ચરથી લઈને વર્ષોથી થતા ઘૂંટણના દુખાવા સુધી.'),
  main=[
   (('Trauma and fracture', 'ટ્રોમા અને ફ્રેક્ચર'), [
    (('Fracture', 'ફ્રેક્ચર'), ('Plaster or surgery, depending on the break.', 'તૂટેલા હાડકાની સ્થિતિ પ્રમાણે પ્લાસ્ટર અથવા સર્જરી.')),
    (('Accident injuries', 'અકસ્માતની ઇજા'), ('Injury care at any hour through emergency.', 'ઇમરજન્સી દ્વારા કોઈ પણ સમયે ઇજાની સારવાર.'))]),
   (('Joint replacement', 'સાંધો બદલવો'), [
    (('Knee replacement (TKR)', 'ઘૂંટણનો સાંધો બદલવો (TKR)'), ('For a badly worn knee that hurts even at rest.', 'બેઠાં પણ દુખતા, ખૂબ ઘસાયેલા ઘૂંટણ માટે.')),
    (('Hip replacement (THR)', 'થાપાનો સાંધો બદલવો (THR)'), ('For a worn or broken hip joint.', 'ઘસાયેલા કે તૂટેલા થાપાના સાંધા માટે.'))]),
   (('Arthroscopy', 'આર્થ્રોસ્કોપી'), [
    (('Keyhole joint surgery', 'દૂરબીનથી સાંધાની સર્જરી'), ('A camera is used to see and treat inside the joint.', 'કેમેરાથી સાંધાની અંદર જોઈને સારવાર.')),
    (('Ligament and sports injury', 'લિગામેન્ટ અને રમતની ઇજા'), ('Twists, sprains and torn ligaments.', 'મચકોડ અને લિગામેન્ટ ફાટવાની ઇજા.'))]),
   (('Spine', 'કરોડરજ્જુ'), [
    (('Spine surgery', 'કરોડરજ્જુની સર્જરી'), ('For nerve pressure that medicine has not settled.', 'દવાથી રાહત ન મળે તેવા નસના દબાણ માટે.')),
    (('Slipped disc and sciatica', 'ગાદી ખસવી અને સાયટિકા'), ('Back pain that runs down the leg, with tingling or numbness.', 'કમરથી પગ સુધી જતો દુખાવો, ઝણઝણાટી કે ખાલી ચડવી.'))]),
  ],
  probs=[
   (('Knee pain', 'ઘૂંટણનો દુખાવો'), ('Pain on stairs, swelling or a knee that locks.', 'દાદર ચઢતાં દુખાવો, સોજો કે ઘૂંટણ જકડાઈ જવું.')),
   (('Arthritis', 'સંધિવા (આર્થરાઇટિસ)'), ('Stiff, aching joints, often worse in the morning.', 'સાંધા જકડાવા અને દુખવા, સવારે વધારે તકલીફ.')),
   (('Back pain', 'કમરનો દુખાવો'), ('Pain from lifting, long sitting or a strained muscle.', 'વજન ઊંચકવાથી, લાંબું બેસવાથી કે સ્નાયુ ખેંચાવાથી થતો દુખાવો.')),
   (('Neck pain', 'ગરદનનો દુખાવો'), ('Stiff neck, or pain going down the arm.', 'ગરદન અકડાવી કે હાથ સુધી જતો દુખાવો.')),
   (('Frozen shoulder', 'ખભો જકડાવો'), ('A painful shoulder that will not lift fully.', 'ખભો દુખે અને પૂરો ઊંચો ન થાય.')),
   (('Dislocation', 'સાંધો ઊતરી જવો'), ('Do not pull it yourself. Come to emergency.', 'જાતે ખેંચશો નહીં. ઇમરજન્સીમાં આવો.')),
   (('Heel pain', 'એડીનો દુખાવો'), ('Often worst with the first steps in the morning.', 'સવારે પહેલાં ડગલાં ભરતાં સૌથી વધુ દુખાવો.')),
   (('Uric acid and gout', 'યુરિક એસિડ અને ગાઉટ'), ('Sudden pain and swelling, often in the big toe.', 'અચાનક દુખાવો અને સોજો, ઘણી વાર પગના અંગૂઠામાં.')),
   (('Tennis elbow', 'કોણીનો દુખાવો'), ('Elbow pain when gripping or lifting.', 'પકડતાં કે ઊંચકતાં કોણીમાં દુખાવો.')),
   (('Numb or tingling hand', 'હાથમાં ખાલી ચડવી'), ('A nerve may be pressed at the wrist or neck.', 'કાંડા કે ગરદન પાસે નસ દબાતી હોઈ શકે.')),
   (('Weak bones', 'નબળાં હાડકાં'), ('Osteoporosis check and advice, mainly after 50.', 'ખાસ કરીને 50 વર્ષ પછી ઓસ્ટિયોપોરોસિસની તપાસ અને સલાહ.')),
   (('Plaster and splint', 'પ્લાસ્ટર અને પાટો'), ('Fitting, checking and removal.', 'પ્લાસ્ટર લગાવવું, તપાસવું અને કાઢવું.'))]),
 dict(id='priyal', tab='dental', name=('Dr. Priyal Shah', 'ડૉ. પ્રિયલ શાહ'), role=('Dental Surgeon, cosmetic care', 'ડેન્ટલ સર્જન, કોસ્મેટિક સારવાર'), dept=('Dental and cosmetic', 'ડેન્ટલ અને કોસ્મેટિક'), opd=[(660, 720), (1080, 1140)],
  short=('Root canal, implant, cosmetic surgery', 'રૂટ કેનાલ, ઇમ્પ્લાન્ટ, કોસ્મેટિક સર્જરી'),
  intro=('For toothache, gums, missing teeth and regular check-ups, for children and adults. Cosmetic surgery is available in the same department.', 'દાંતનો દુખાવો, પેઢાં, પડી ગયેલા દાંત અને નિયમિત તપાસ માટે, બાળકો અને મોટાઓ માટે. કોસ્મેટિક સર્જરી પણ આ જ વિભાગમાં ઉપલબ્ધ છે.'),
  main=[
   (('Cosmetic surgery', 'કોસ્મેટિક સર્જરી'), [
    (('Cosmetic consultation', 'કોસ્મેટિક કન્સલ્ટેશન'), ('A private talk about what you want to change and what is suitable for you.', 'તમે શું બદલવા માંગો છો અને તમારા માટે શું યોગ્ય છે તે અંગે ખાનગીમાં વાત.')),
    (('Smile and teeth whitening', 'સ્માઇલ અને દાંત સફેદ કરવા'), ('What will and will not work for your teeth.', 'તમારા દાંત માટે શું કામ કરશે અને શું નહીં.'))]),
   (('Saving a tooth', 'દાંત બચાવવો'), [
    (('Root canal', 'રૂટ કેનાલ'), ('Saves a tooth with deep decay or infection.', 'ઊંડો સડો કે ચેપ લાગેલા દાંતને બચાવે છે.')),
    (('Filling', 'દાંતમાં સિમેન્ટ / ફિલિંગ'), ('Stops a small cavity before it reaches the nerve.', 'નાનો સડો નસ સુધી પહોંચે તે પહેલાં અટકાવે છે.')),
    (('Crown', 'કેપ'), ('Covers and protects a weak tooth.', 'નબળા દાંતને ઢાંકીને સુરક્ષિત રાખે છે.'))]),
   (('Missing teeth', 'પડી ગયેલા દાંત'), [
    (('Dental implant', 'ડેન્ટલ ઇમ્પ્લાન્ટ'), ('A fixed replacement for a missing tooth.', 'પડી ગયેલા દાંતની જગ્યાએ ફિક્સ દાંત.')),
    (('Bridge', 'બ્રિજ'), ('Fills a gap with support from the teeth beside it.', 'બાજુના દાંતના ટેકાથી ખાલી જગ્યા ભરે છે.')),
    (('Dentures', 'ચોકઠું (ડેન્ચર)'), ('Removable teeth for chewing and speech.', 'ચાવવા અને બોલવા માટે કાઢી શકાય તેવા દાંત.'))]),
   (('Tooth removal', 'દાંત કાઢવો'), [
    (('Wisdom tooth', 'ડહાપણની દાઢ'), ('Removed when it has no room or keeps hurting.', 'જગ્યા ન હોય કે વારંવાર દુખે ત્યારે કાઢવામાં આવે છે.')),
    (('Damaged tooth', 'બગડેલો દાંત'), ('When a tooth cannot be saved.', 'દાંત બચાવી ન શકાય ત્યારે.'))]),
  ],
  probs=[
   (('Toothache', 'દાંતનો દુખાવો'), ('Pain with chewing, or at night, needs an early check.', 'ચાવતાં કે રાત્રે દુખાવો થાય તો વહેલી તપાસ કરાવો.')),
   (('Sensitive teeth', 'ઠંડું-ગરમ લાગવું'), ('Sharp pain with cold, hot or sweet food.', 'ઠંડું, ગરમ કે ગળ્યું ખાતાં કળતર.')),
   (('Bleeding gums', 'પેઢાંમાંથી લોહી'), ('Swollen gums or loose teeth.', 'પેઢાં સૂજવાં કે દાંત હલવા.')),
   (('Teeth cleaning', 'દાંતની સફાઈ'), ('Removes tartar that brushing cannot.', 'બ્રશથી ન નીકળતી છારી દૂર કરે છે.')),
   (('Bad breath', 'મોઢામાંથી વાસ'), ('Often comes from gums or a hidden cavity.', 'ઘણી વાર પેઢાં કે છૂપા સડાને કારણે હોય છે.')),
   (('Broken tooth', 'તૂટેલો દાંત'), ('Keep the piece in milk and come quickly.', 'ટુકડો દૂધમાં રાખો અને જલદી આવો.')),
   (('Mouth ulcers', 'મોઢામાં ચાંદાં'), ('An ulcer that stays over two weeks must be checked.', 'બે અઠવાડિયાંથી વધુ રહેતા ચાંદાની તપાસ જરૂરી છે.')),
   (('Crooked teeth', 'વાંકાચૂકા દાંત'), ('Advice on whether and when to straighten them.', 'દાંત સીધા કરવા જોઈએ કે નહીં અને ક્યારે, તેની સલાહ.')),
   (('Jaw pain', 'જડબાનો દુખાવો'), ('Clicking, stiffness or pain while opening the mouth.', 'મોઢું ખોલતાં અવાજ, જકડાવું કે દુખાવો.')),
   (('Children’s teeth', 'બાળકોના દાંત'), ('First check-up, cavities and brushing habits.', 'પહેલી તપાસ, સડો અને બ્રશ કરવાની ટેવ.'))]),
 dict(id='kaushal', tab='medicine', name=('Dr. Kaushal Patel', 'ડૉ. કૌશલ પટેલ'), role=('M.D. Medicine', 'એમ.ડી. મેડિસિન'), dept=('Medicine', 'મેડિસિન'), opd=[(840, 900), (1110, 1200)],
  short=('Fever, diabetes, BP, thyroid, heart and breathing', 'તાવ, ડાયાબિટીસ, બીપી, થાઇરોઇડ, હૃદય અને શ્વાસ'),
  intro=('For fever, sugar, blood pressure and other illness that is treated with medicine and regular follow-up.', 'તાવ, સુગર, બ્લડ પ્રેશર અને દવા તથા નિયમિત તપાસથી સારવાર થતી બીમારીઓ માટે.'),
  main=[
   (('Fever and infection', 'તાવ અને ચેપ'), [
    (('Typhoid', 'ટાઇફોઇડ'), ('Long fever with weakness and stomach upset.', 'લાંબો તાવ, નબળાઈ અને પેટની તકલીફ.')),
    (('Malaria', 'મેલેરિયા'), ('Fever with chills that comes and goes.', 'ઠંડી લાગીને આવતો-જતો તાવ.')),
    (('Dengue', 'ડેન્ગ્યુ'), ('High fever with body ache. Platelets are watched with blood tests.', 'શરીરના દુખાવા સાથે ઊંચો તાવ. લોહીની તપાસથી પ્લેટલેટ્સ પર નજર રખાય છે.')),
    (('Chikungunya and viral fever', 'ચિકનગુનિયા અને વાયરલ તાવ'), ('Fever with joint pain, cold or tiredness.', 'સાંધાના દુખાવા, શરદી કે થાક સાથે તાવ.'))]),
   (('Long-term illness', 'લાંબા ગાળાની બીમારી'), [
    (('Diabetes', 'ડાયાબિટીસ'), ('Sugar control, medicines and diet advice.', 'સુગર નિયંત્રણ, દવા અને ખોરાકની સલાહ.')),
    (('High BP', 'હાઈ બીપી'), ('Often has no symptoms, so regular checks matter.', 'ઘણી વાર લક્ષણ નથી હોતાં, તેથી નિયમિત માપવું જરૂરી છે.')),
    (('Thyroid', 'થાઇરોઇડ'), ('Tiredness, weight change or a swelling in the neck.', 'થાક, વજનમાં ફેરફાર કે ગળામાં સોજો.')),
    (('Cholesterol', 'કોલેસ્ટ્રોલ'), ('A simple blood test shows the risk to your heart.', 'લોહીની સાદી તપાસથી હૃદય પરનું જોખમ જાણી શકાય.'))]),
   (('Heart care', 'હૃદયની સારવાર'), [
    (('Heart disease', 'હૃદયરોગ'), ('Assessment, medicines and follow-up.', 'તપાસ, દવા અને ફોલો-અપ.')),
    (('Chest pain', 'છાતીનો દુખાવો'), ('This is an emergency. Call or come at once.', 'આ ઇમરજન્સી છે. તરત ફોન કરો અથવા આવો.'))]),
   (('Chest and breathing', 'છાતી અને શ્વાસ'), [
    (('Asthma', 'દમ (અસ્થમા)'), ('Wheezing or tight breathing, often at night.', 'શ્વાસમાં સીટી જેવો અવાજ કે શ્વાસ ચડવો, ઘણી વાર રાત્રે.')),
    (('Pneumonia and long cough', 'ન્યુમોનિયા અને લાંબી ઉધરસ'), ('A cough beyond two weeks needs a chest check.', 'બે અઠવાડિયાંથી વધુ ઉધરસ રહે તો છાતીની તપાસ કરાવો.'))]),
  ],
  probs=[
   (('Cold, cough and flu', 'શરદી, ઉધરસ અને ફ્લૂ'), ('Rest, fluids and medicine when needed.', 'આરામ, પ્રવાહી અને જરૂર પડે તો દવા.')),
   (('Acidity and gas', 'એસિડિટી અને ગેસ'), ('Burning, bloating or sour burps.', 'બળતરા, પેટ ફૂલવું કે ખાટા ઓડકાર.')),
   (('Loose motion and vomiting', 'ઝાડા અને ઊલટી'), ('Start ORS early. Come if there is blood or weakness.', 'વહેલું ORS શરૂ કરો. લોહી કે નબળાઈ હોય તો આવો.')),
   (('Jaundice and liver problems', 'કમળો અને લિવરની તકલીફ'), ('Yellow eyes, dark urine or loss of appetite.', 'આંખો પીળી, ઘેરો પેશાબ કે ભૂખ ન લાગવી.')),
   (('Urine infection', 'પેશાબનો ચેપ'), ('Burning, frequent urine or fever.', 'બળતરા, વારંવાર પેશાબ કે તાવ.')),
   (('Kidney disease', 'કિડનીની બીમારી'), ('Swelling, less urine or raised creatinine.', 'સોજા, ઓછો પેશાબ કે વધેલું ક્રિએટિનિન.')),
   (('Low haemoglobin', 'ઓછું હિમોગ્લોબિન'), ('Tiredness and breathlessness. The cause is found and treated.', 'થાક અને શ્વાસ ચડવો. કારણ શોધીને સારવાર.')),
   (('Vitamin D and B12 deficiency', 'વિટામિન D અને B12 ની ઊણપ'), ('Body ache, tiredness or tingling.', 'શરીરનો દુખાવો, થાક કે ઝણઝણાટી.')),
   (('Headache and migraine', 'માથાનો દુખાવો અને માઇગ્રેન'), ('Finding the cause before treating the pain.', 'દુખાવાની સારવાર પહેલાં કારણ શોધવું.')),
   (('Giddiness', 'ચક્કર'), ('BP, sugar and the inner ear are common causes.', 'બીપી, સુગર અને અંદરના કાનની તકલીફ સામાન્ય કારણ છે.')),
   (('Allergy', 'એલર્જી'), ('Sneezing, itching or rash that keeps returning.', 'વારંવાર છીંક, ખંજવાળ કે ચકામા.')),
   (('Weakness on one side', 'શરીરની એક બાજુ નબળાઈ'), ('It may be a stroke. Come to emergency at once.', 'લકવો હોઈ શકે. તરત ઇમરજન્સીમાં આવો.')),
   (('Health check-up', 'હેલ્થ ચેક-અપ'), ('Routine review of BP, sugar and reports.', 'બીપી, સુગર અને રિપોર્ટની નિયમિત તપાસ.'))]),
]
# what the hospital offers; the first two are shown largest
FAC = [
 (('24×7 emergency OPD', '24×7 ઇમરજન્સી OPD'), ('Doctors, ICU and operation theatre ready at any hour, on any day.', 'ડૉક્ટર, ICU અને ઓપરેશન થિયેટર કોઈ પણ દિવસે, કોઈ પણ સમયે તૈયાર.')),
 (('Mediclaim and cashless', 'મેડિક્લેમ અને કેશલેસ'), ('Send your policy on WhatsApp and we will help with the papers.', 'તમારી પોલિસી WhatsApp પર મોકલો, કાગળોમાં અમે મદદ કરીશું.')),
 (('Major operation theatre', 'મેજર ઓપરેશન થિયેટર'), ('For planned and emergency surgery', 'પ્લાન કરેલી અને ઇમરજન્સી સર્જરી માટે')),
 (('Minor operation theatre', 'માઇનર ઓપરેશન થિયેટર'), ('For stitches, dressing and small procedures', 'ટાંકા, ડ્રેસિંગ અને નાની સારવાર માટે')),
 (('ICU', 'ICU'), ('Close watch for serious patients', 'ગંભીર દર્દીઓ પર સતત દેખરેખ')),
 (('Lab and diagnostics', 'લેબ અને ડાયગ્નોસ્ટિક'), ('Laboratory, digital X-ray and sonography', 'લેબોરેટરી, ડિજિટલ એક્સ-રે અને સોનોગ્રાફી')),
 (('Special room', 'સ્પેશિયલ રૂમ'), ('A private room for one patient', 'એક દર્દી માટે અલગ રૂમ')),
 (('Semi-special room', 'સેમી સ્પેશિયલ રૂમ'), ('A shared room with fewer beds', 'ઓછા બેડવાળો રૂમ')),
 (('General ward', 'જનરલ વોર્ડ'), ('Economical beds with nursing care', 'નર્સિંગ સંભાળ સાથે પરવડે તેવા બેડ')),
 (('Medical store', 'મેડિકલ સ્ટોર'), ('Medicines in the hospital', 'દવા હોસ્પિટલમાં જ')),
]

# surgery table: group, name, signs, how it is done, looking after you afterwards
SURG = [
 ('lap', ('Hernia (eTEP)', 'હર્નિયા (eTEP)'), ('Bulge in the groin or belly, heaviness', 'જાંઘ કે પેટમાં ઉપસેલો ભાગ, ભારેપણું'), ('Keyhole cuts, mesh placed behind the muscle', 'નાના કાણાં, સ્નાયુ પાછળ જાળી'), ('Early walking, advice on lifting weight', 'વહેલું ચાલવું, વજન ઊંચકવા અંગે સલાહ')),
 ('lap', ('Gall bladder stone', 'પિત્તાશયની પથરી'), ('Upper right belly pain, vomiting', 'ઉપરના જમણા પેટમાં દુખાવો, ઊલટી'), ('Gall bladder removed through keyhole cuts', 'નાના કાણાં દ્વારા પિત્તાશય કાઢવું'), ('Light food first, stitch check', 'શરૂઆતમાં હળવો ખોરાક, ટાંકાની તપાસ')),
 ('lap', ('Appendix', 'એપેન્ડિક્સ'), ('Lower right belly pain, fever', 'નીચેના જમણા પેટમાં દુખાવો, તાવ'), ('Infected appendix removed through keyhole cuts', 'નાના કાણાં દ્વારા ચેપવાળું એપેન્ડિક્સ કાઢવું'), ('Antibiotics if needed, wound check', 'જરૂર હોય તો એન્ટિબાયોટિક, ઘાની તપાસ')),
 ('uro', ('PCNL', 'PCNL'), ('Larger kidney stone, side pain', 'કિડનીની મોટી પથરી, પડખામાં દુખાવો'), ('One small opening in the back', 'પીઠમાં એક નાનું કાણું'), ('Fluids, urine watch, repeat scan', 'વધુ પાણી, પેશાબની દેખરેખ, ફરી સ્કેન')),
 ('uro', ('URS', 'URS'), ('Stone stuck in the ureter, sharp pain', 'મૂત્રનળીમાં અટકેલી પથરી, તીવ્ર દુખાવો'), ('Scope through the urinary passage, no cut', 'પેશાબના માર્ગે દૂરબીન, કાપો નહીં'), ('A stent may stay for a short time', 'થોડા સમય માટે સ્ટેન્ટ રાખવો પડે')),
 ('uro', ('RIRS', 'RIRS'), ('Stone inside the kidney', 'કિડનીની અંદર પથરી'), ('Flexible scope and laser, no cut', 'વળી શકે તેવું દૂરબીન અને લેસર, કાપો નહીં'), ('Fluids, stent removal date', 'વધુ પાણી, સ્ટેન્ટ કાઢવાની તારીખ')),
 ('uro', ('Prostate (TURP)', 'પ્રોસ્ટેટ (TURP)'), ('Weak urine flow, getting up at night', 'પેશાબની ધીમી ધાર, રાત્રે ઊઠવું'), ('Scope through the urinary passage, no external cut', 'પેશાબના માર્ગે દૂરબીન, બહાર કાપો નહીં'), ('Catheter for a short time, fluids', 'થોડા સમય માટે નળી, વધુ પાણી')),
 ('laser', ('Piles', 'હરસ'), ('Bleeding, itching, lump', 'લોહી, ખંજવાળ, મસા'), ('Laser shrinks the swollen tissue', 'લેસરથી સૂજેલો ભાગ સંકોચાય'), ('Fibre, water, warm water soaks', 'રેસાવાળો ખોરાક, પાણી, ગરમ પાણીનો શેક')),
 ('laser', ('Fissure', 'ફિશર'), ('Sharp pain while passing stool', 'મળ ત્યાગ વખતે તીવ્ર દુખાવો'), ('Laser treatment when medicine does not help', 'દવાથી ફરક ન પડે ત્યારે લેસર સારવાર'), ('Soft diet, avoid straining', 'નરમ ખોરાક, જોર ન કરવું')),
 ('laser', ('Fistula', 'ભગંદર'), ('Pus near the anus again and again', 'ગુદા પાસે વારંવાર પરુ'), ('Laser closes the tunnel from inside', 'લેસરથી માર્ગ અંદરથી બંધ કરાય'), ('Regular dressing and follow-up', 'નિયમિત ડ્રેસિંગ અને ફોલો-અપ')),
 ('ortho', ('Fracture fixation', 'ફ્રેક્ચરની સર્જરી'), ('Broken bone that has moved', 'ખસી ગયેલું તૂટેલું હાડકું'), ('Bone set and held with plate, rod or screws', 'પ્લેટ, સળિયા કે સ્ક્રૂથી હાડકું ગોઠવવું'), ('X-ray follow-up, exercises', 'ફોલો-અપ એક્સ-રે, કસરત')),
 ('ortho', ('Knee or hip replacement (TKR / THR)', 'ઘૂંટણ કે થાપાનો સાંધો (TKR / THR)'), ('Pain at rest, trouble walking', 'બેઠાં પણ દુખાવો, ચાલવામાં તકલીફ'), ('Worn joint replaced with an artificial one', 'ઘસાયેલા સાંધાની જગ્યાએ કૃત્રિમ સાંધો'), ('Guided walking and physiotherapy', 'મદદથી ચાલવું અને ફિઝિયોથેરાપી')),
 ('ortho', ('Arthroscopy', 'આર્થ્રોસ્કોપી'), ('Locking, swelling, ligament injury', 'સાંધો અટકવો, સોજો, લિગામેન્ટની ઇજા'), ('Camera and fine tools through small cuts', 'નાના કાપા દ્વારા કેમેરા અને ઝીણાં સાધનો'), ('Ice, rest, step-by-step exercise', 'બરફ, આરામ, ધીમે ધીમે કસરત')),
 ('ortho', ('Spine surgery', 'કરોડરજ્જુની સર્જરી'), ('Leg pain, numbness, weakness', 'પગમાં દુખાવો, ખાલી ચડવી, નબળાઈ'), ('Pressure on the nerve is released', 'નસ પરનું દબાણ દૂર કરવું'), ('Posture advice, guided movement', 'બેસવા-ઊઠવાની સલાહ, મદદથી હલનચલન')),
 ('dental', ('Dental implant', 'ડેન્ટલ ઇમ્પ્લાન્ટ'), ('Missing tooth, trouble chewing', 'પડી ગયેલો દાંત, ચાવવામાં તકલીફ'), ('A small post is placed in the jaw, then a tooth', 'જડબામાં નાનો સ્ક્રૂ, પછી દાંત'), ('Soft food, cleaning advice', 'નરમ ખોરાક, સફાઈની સલાહ')),
]
FC = [('all', ('All', 'બધા')), ('gen', ('Visiting us', 'મુલાકાત')), ('sur', ('Surgery', 'સર્જરી')), ('ort', ('Orthopedic', 'ઓર્થોપેડિક')), ('den', ('Dental', 'ડેન્ટલ')), ('med', ('Medicine', 'મેડિસિન'))]
FAQ = [
 ('gen', 'How do I book an appointment?', f'Send a WhatsApp message or call {SHOW}. Your time is confirmed when the hospital replies.', 'એપોઇન્ટમેન્ટ કેવી રીતે લેવી?', f'WhatsApp કરો અથવા {SHOW} પર ફોન કરો. હોસ્પિટલ જવાબ આપે ત્યારે તમારો સમય નક્કી થાય છે.'),
 ('gen', 'What are the OPD days?', 'OPD runs from Monday to Saturday. Each doctor has different hours, listed on the Doctors page.', 'OPD કયા દિવસે હોય છે?', 'OPD સોમવારથી શનિવાર ચાલે છે. દરેક ડૉક્ટરનો સમય અલગ છે, જે ડૉક્ટર્સ પેજ પર છે.'),
 ('gen', 'What should I bring on my first visit?', 'Old reports, X-rays or scans, a list of your medicines and an ID. Bring your insurance card if you plan to use cashless.', 'પહેલી મુલાકાતમાં શું લાવવું?', 'જૂના રિપોર્ટ, એક્સ-રે કે સ્કેન, ચાલુ દવાઓની યાદી અને ઓળખપત્ર. કેશલેસ માટે ઇન્શ્યોરન્સ કાર્ડ પણ લાવો.'),
 ('gen', 'Is cashless treatment available?', 'Yes. Cover depends on your insurance company and policy, so share your policy details before a planned admission.', 'કેશલેસ સારવાર મળે છે?', 'હા. કવર તમારી વીમા કંપની અને પોલિસી પર આધાર રાખે છે, તેથી દાખલ થતાં પહેલાં પોલિસીની વિગત મોકલો.'),
 ('gen', 'What should I do in an emergency?', f'Call {SHOW} at any hour or come straight to the hospital. For an ambulance in Gujarat, dial 108.', 'ઇમરજન્સીમાં શું કરવું?', f'કોઈ પણ સમયે {SHOW} પર ફોન કરો અથવા સીધા હોસ્પિટલ આવો. ગુજરાતમાં એમ્બ્યુલન્સ માટે 108 ડાયલ કરો.'),
 ('gen', 'Can I get an X-ray, sonography or blood test here?', 'Yes. Digital X-ray, sonography and the laboratory are in the hospital.', 'એક્સ-રે, સોનોગ્રાફી કે લોહીની તપાસ અહીં થાય છે?', 'હા. ડિજિટલ એક્સ-રે, સોનોગ્રાફી અને લેબોરેટરી હોસ્પિટલમાં જ છે.'),
 ('sur', 'Does piles always need an operation?', 'No. Early piles often settle with medicine, fibre and water. Laser or surgery is advised when bleeding or the lump keeps coming back.', 'હરસમાં હંમેશાં ઓપરેશન જરૂરી છે?', 'ના. શરૂઆતના હરસમાં ઘણી વાર દવા, રેસાવાળો ખોરાક અને પાણીથી રાહત મળે છે. લોહી કે મસા વારંવાર થાય તો લેસર કે સર્જરીની સલાહ અપાય છે.'),
 ('sur', 'What is laparoscopic surgery?', 'The surgeon works through a few small cuts with a camera. There is usually less pain and a quicker return to routine than with one long cut.', 'લેપ્રોસ્કોપિક સર્જરી એટલે શું?', 'સર્જન કેમેરાની મદદથી નાના કાપા દ્વારા ઓપરેશન કરે છે. એક મોટા કાપાની સરખામણીમાં સામાન્ય રીતે દુખાવો ઓછો અને રૂટિન જલદી શરૂ થાય છે.'),
 ('sur', 'Can a hernia heal without surgery?', 'A hernia does not close by itself. If it is small and painless the surgeon may watch it. Sudden pain, hardness or vomiting needs urgent care.', 'હર્નિયા સર્જરી વગર મટે?', 'હર્નિયા પોતાની મેળે બંધ થતું નથી. નાનું અને દુખાવા વગરનું હોય તો સર્જન દેખરેખ રાખી શકે. અચાનક દુખાવો, કઠણ થવું કે ઊલટી થાય તો તરત આવો.'),
 ('sur', 'Can gall bladder stones be dissolved with medicine?', 'Usually not in a lasting way. If the stones cause pain, removing the gall bladder is the standard treatment.', 'પિત્તાશયની પથરી દવાથી ઓગળે?', 'મોટે ભાગે કાયમ માટે નહીં. પથરીથી દુખાવો થતો હોય તો પિત્તાશય કાઢવું એ પ્રમાણભૂત સારવાર છે.'),
 ('sur', 'How do I know if my stomach pain is appendix?', 'It often starts near the navel and moves to the lower right side, with fever or vomiting. Do not wait. Get examined the same day.', 'પેટનો દુખાવો એપેન્ડિક્સનો છે કે નહીં કેવી રીતે ખબર પડે?', 'ઘણી વાર દુખાવો નાભિ પાસેથી શરૂ થઈ નીચે જમણી બાજુ જાય છે, સાથે તાવ કે ઊલટી હોય. રાહ ન જુઓ, તે જ દિવસે તપાસ કરાવો.'),
 ('sur', 'Do all kidney stones need surgery?', 'No. Small stones may pass with fluids and medicine. Size, place, pain and infection decide the treatment.', 'દરેક કિડનીની પથરીમાં સર્જરી જરૂરી છે?', 'ના. નાની પથરી પાણી અને દવાથી નીકળી શકે છે. કદ, જગ્યા, દુખાવો અને ચેપ પરથી સારવાર નક્કી થાય છે.'),
 ('sur', 'How long will I stay in hospital?', 'It depends on the operation and your health. Your surgeon will tell you the expected stay, recovery and cost before you decide.', 'હોસ્પિટલમાં કેટલા દિવસ રહેવું પડે?', 'તે ઓપરેશન અને તમારી તબિયત પર આધાર રાખે છે. તમે નિર્ણય લો તે પહેલાં સર્જન રોકાણ, સાજા થવાનો સમય અને ખર્ચ જણાવશે.'),
 ('sur', 'Can I eat before surgery?', 'You will be told exactly when to stop food and water. Also tell us about every medicine you take, especially for sugar, BP or blood thinning.', 'સર્જરી પહેલાં ખાઈ શકાય?', 'ખોરાક અને પાણી ક્યારે બંધ કરવું તે તમને ચોક્કસ જણાવવામાં આવશે. સુગર, બીપી કે લોહી પાતળું કરવાની દવા લેતા હો તો ખાસ કહો.'),
 ('ort', 'My knee hurts on stairs. Do I need a replacement?', 'Most knee pain is first treated with medicine, exercise and weight control. Replacement is for badly worn joints that limit daily life.', 'દાદર ચઢતાં ઘૂંટણ દુખે છે. સાંધો બદલવો પડે?', 'મોટા ભાગે પહેલાં દવા, કસરત અને વજન નિયંત્રણથી સારવાર થાય છે. ખૂબ ઘસાયેલા અને રોજિંદા જીવનમાં તકલીફ આપતા સાંધા માટે બદલવાની સલાહ અપાય છે.'),
 ('ort', 'How soon can I walk after knee replacement?', 'Many people start walking with support within a day or two. Your surgeon will set the pace for you.', 'ઘૂંટણ બદલ્યા પછી ક્યારે ચાલી શકાય?', 'ઘણા દર્દીઓ એક-બે દિવસમાં ટેકાથી ચાલવાનું શરૂ કરે છે. તમારા માટેની ગતિ સર્જન નક્કી કરશે.'),
 ('ort', 'What should I do right after a fracture?', 'Keep the part still, do not try to straighten it, and do not eat until a doctor has seen you. Come to emergency.', 'ફ્રેક્ચર થાય તો તરત શું કરવું?', 'તે ભાગ હલાવો નહીં, સીધો કરવાનો પ્રયત્ન ન કરો અને ડૉક્ટર જુએ ત્યાં સુધી કંઈ ખાશો નહીં. ઇમરજન્સીમાં આવો.'),
 ('ort', 'When is back pain serious?', 'See a doctor soon if you have leg weakness, numbness, fever, or trouble controlling urine or stool.', 'કમરનો દુખાવો ક્યારે ગંભીર ગણાય?', 'પગમાં નબળાઈ, ખાલી ચડવી, તાવ, અથવા પેશાબ કે મળ પર કાબૂ ન રહે તો તરત ડૉક્ટરને બતાવો.'),
 ('ort', 'How long does a plaster stay on?', 'Often some weeks, depending on the bone, the break and your age. Come back at once if fingers or toes turn blue, cold or numb.', 'પ્લાસ્ટર કેટલા સમય રાખવું પડે?', 'હાડકું, ઇજા અને ઉંમર પ્રમાણે ઘણી વાર થોડાં અઠવાડિયાં. આંગળીઓ વાદળી, ઠંડી કે સુન્ન થાય તો તરત આવો.'),
 ('ort', 'Is arthroscopy a big operation?', 'It uses small cuts and a camera. Recovery depends on what is repaired inside the joint.', 'આર્થ્રોસ્કોપી મોટું ઓપરેશન છે?', 'તેમાં નાના કાપા અને કેમેરાનો ઉપયોગ થાય છે. સાજા થવાનો સમય સાંધામાં શું રિપેર થયું તેના પર આધાર રાખે છે.'),
 ('den', 'Is a root canal painful?', 'It is done after numbing the tooth, so most people feel pressure more than pain. Mild soreness for a few days is common.', 'રૂટ કેનાલમાં દુખાવો થાય?', 'દાંત સુન્ન કર્યા પછી સારવાર થાય છે, તેથી મોટે ભાગે દુખાવા કરતાં દબાણ અનુભવાય છે. થોડા દિવસ હળવો દુખાવો સામાન્ય છે.'),
 ('den', 'Root canal or removal: which is better?', 'If the tooth can be saved, saving it is usually preferred. The dentist will decide after an examination and X-ray.', 'રૂટ કેનાલ સારી કે દાંત કઢાવવો?', 'દાંત બચી શકે તેમ હોય તો સામાન્ય રીતે બચાવવો સારો. તપાસ અને એક્સ-રે પછી ડેન્ટિસ્ટ નક્કી કરશે.'),
 ('den', 'Who can get a dental implant?', 'Most healthy adults with enough jaw bone. Tell the dentist about diabetes, smoking and your medicines.', 'ડેન્ટલ ઇમ્પ્લાન્ટ કોણ કરાવી શકે?', 'જડબાનું હાડકું પૂરતું હોય તેવા મોટા ભાગના સ્વસ્થ પુખ્ત લોકો. ડાયાબિટીસ, ધૂમ્રપાન અને દવાઓ વિશે ડેન્ટિસ્ટને જણાવો.'),
 ('den', 'Does teeth cleaning loosen teeth?', 'No. It removes tartar. Teeth may feel different because the deposit between them is gone.', 'દાંતની સફાઈથી દાંત ઢીલા થાય?', 'ના. સફાઈથી છારી દૂર થાય છે. વચ્ચેની છારી નીકળવાથી દાંત અલગ લાગી શકે.'),
 ('den', 'How often should I see a dentist?', 'A check-up about every six months suits most people. Bleeding gums or pain should be seen sooner.', 'ડેન્ટિસ્ટ પાસે કેટલી વાર જવું?', 'મોટા ભાગના લોકો માટે દર છ મહિને તપાસ યોગ્ય છે. પેઢાંમાંથી લોહી કે દુખાવો હોય તો વહેલા બતાવો.'),
 ('den', 'When should a child first see a dentist?', 'Around the first birthday, or when the first teeth come in.', 'બાળકને પહેલી વાર ડેન્ટિસ્ટને ક્યારે બતાવવું?', 'પહેલા જન્મદિવસની આસપાસ, અથવા પહેલા દાંત આવે ત્યારે.'),
 ('med', 'When should I see a doctor for fever?', 'If it lasts more than two days, or comes with breathlessness, rash, severe headache, vomiting or confusion. A baby under three months with fever needs care at once.', 'તાવમાં ડૉક્ટરને ક્યારે બતાવવું?', 'બે દિવસથી વધુ રહે, અથવા શ્વાસની તકલીફ, ચકામા, સખત માથાનો દુખાવો, ઊલટી કે મૂંઝવણ સાથે હોય ત્યારે. ત્રણ મહિનાથી નાના બાળકને તાવ હોય તો તરત બતાવો.'),
 ('med', 'What are the warning signs in dengue?', 'Severe stomach pain, repeated vomiting, bleeding from gums or nose, or great weakness, often as the fever comes down. Come to hospital at once.', 'ડેન્ગ્યુમાં જોખમનાં લક્ષણો કયાં?', 'પેટમાં સખત દુખાવો, વારંવાર ઊલટી, પેઢાં કે નાકમાંથી લોહી, અથવા ખૂબ નબળાઈ, ઘણી વાર તાવ ઊતરે ત્યારે. તરત હોસ્પિટલ આવો.'),
 ('med', 'My BP is normal now. Can I stop the tablet?', 'Do not stop by yourself. The tablet may be the reason it is normal. Ask the doctor at your next visit.', 'હવે બીપી નોર્મલ છે. ગોળી બંધ કરી શકાય?', 'પોતાની મેળે બંધ ન કરો. ગોળીને કારણે જ બીપી નોર્મલ હોઈ શકે. આગલી મુલાકાતમાં ડૉક્ટરને પૂછો.'),
 ('med', 'I have diabetes. How often should I get tested?', 'HbA1c is commonly checked every three to six months. Your doctor will also advise on home sugar checks, eyes, kidneys and feet.', 'મને ડાયાબિટીસ છે. કેટલી વાર તપાસ કરાવવી?', 'સામાન્ય રીતે દર ત્રણથી છ મહિને HbA1c તપાસાય છે. ઘરે સુગર માપવા, આંખ, કિડની અને પગની તપાસ અંગે પણ ડૉક્ટર સલાહ આપશે.'),
]
assert len(FAQ) == 30, len(FAQ)

CARE = [
 ('symbols/medical-advice', ('We listen first', 'પહેલાં તમારી વાત'), ('Tell us what hurts, since when, and what worries you. Bring someone from home.', 'શું દુખે છે, ક્યારથી અને શેની ચિંતા છે તે કહો. ઘરમાંથી કોઈને સાથે લાવો.')),
 ('symbols/i-note_action', ('You understand, then decide', 'સમજો, પછી નક્કી કરો'), ('Your problem, the choices and the cost are explained before any treatment.', 'સારવાર પહેલાં તકલીફ, વિકલ્પો અને ખર્ચ સમજાવવામાં આવે છે.')),
 ('people/nurse', ('Someone is here at night', 'રાત્રે પણ સંભાળ'), ('Emergency, ICU and ward care run day and night.', 'ઇમરજન્સી, ICU અને વોર્ડ દિવસ-રાત ચાલુ.')),
 ('symbols/health', ('Care goes on after you go home', 'ઘરે ગયા પછી પણ'), ('Follow-up visits, dressing and a number you can message.', 'ફોલો-અપ, ડ્રેસિંગ અને મેસેજ કરી શકાય તેવો નંબર.')),
]
PH = [('building', 1448, 900, ('Ami Hospital, Waghodia Road', 'અમી હોસ્પિટલ, વાઘોડિયા રોડ')), ('waiting', 1448, 1086, ('Waiting area', 'વેઇટિંગ એરિયા')), ('ot', 1164, 840, ('Operation theatre', 'ઓપરેશન થિયેટર')), ('room', 1110, 906, ('Special room', 'સ્પેશિયલ રૂમ')),
      ('ward', 1360, 906, ('General ward', 'જનરલ વોર્ડ')), ('reception', 1050, 900, ('Reception', 'રિસેપ્શન')), ('dental', 656, 906, ('Dental room', 'ડેન્ટલ રૂમ'))]
ADDR = ('Opp. Adarsh Hostel, near Ambe School, Bapod Jakat Naka, Waghodia Road, Vadodara, Gujarat 390019', 'આદર્શ હોસ્ટેલ સામે, અંબે સ્કૂલ પાસે, બાપોદ જકાત નાકા, વાઘોડિયા રોડ, વડોદરા, ગુજરાત 390019')

CASHLESS = [
 (('Message your policy details', 'પોલિસીની વિગત મોકલો'), ('Send a photo of your insurance card on WhatsApp.', 'ઇન્શ્યોરન્સ કાર્ડનો ફોટો WhatsApp પર મોકલો.')),
 (('We check your cover', 'અમે કવર તપાસીએ'), ('The hospital desk asks your insurer about approval.', 'હોસ્પિટલનો સ્ટાફ વીમા કંપની પાસે મંજૂરી અંગે પૂછપરછ કરે છે.')),
 (('Get admitted', 'દાખલ થાઓ'), ('Bring the card, an ID and your reports on the day.', 'તે દિવસે કાર્ડ, ઓળખપત્ર અને રિપોર્ટ સાથે લાવો.')),
 (('Settle only what is not covered', 'બાકીની રકમ જ ચૂકવો'), ('You pay for anything your policy leaves out.', 'પોલિસીમાં ન આવતો ખર્ચ જ તમારે ચૂકવવાનો રહે.')),
]

# the moving line on Home: plain names people use, no medical terms
STRIP = [('Ortho care', 'હાડકાંની સારવાર'), ('Dental services', 'દાંતની સારવાર'), ('Surgical care', 'સર્જરી'), ('Medicine and fever care', 'તાવ અને બીમારીની સારવાર'), ('Joint and knee care', 'સાંધા અને ઘૂંટણની સારવાર'), ('Laser treatment', 'લેસર સારવાર'),
         ('Kidney stone care', 'પથરીની સારવાર'), ('Diabetes and BP care', 'ડાયાબિટીસ અને બીપીની સારવાર'), ('Accident care', 'અકસ્માતની સારવાર'), ('Children’s teeth', 'બાળકોના દાંત'), ('Cosmetic care', 'કોસ્મેટિક સારવાર'), ('24×7 emergency', '24×7 ઇમરજન્સી')]
# which surgery details open under which service name
SURG_OF = {'Hernia': ['Hernia (eTEP)'], 'Gall bladder stone': ['Gall bladder stone'], 'Appendix': ['Appendix'], 'Piles': ['Piles'], 'Fissure': ['Fissure'], 'Fistula': ['Fistula'],
           'Kidney stone laser (RIRS)': ['RIRS'], 'Large kidney stone (PCNL)': ['PCNL'], 'Ureteric stone laser (URS)': ['URS'], 'Prostate surgery (TURP)': ['Prostate (TURP)'],
           'Fracture': ['Fracture fixation'], 'Spine surgery': ['Spine surgery'], 'Knee replacement (TKR)': ['Knee or hip replacement (TKR / THR)'], 'Hip replacement (THR)': ['Knee or hip replacement (TKR / THR)'],
           'Keyhole joint surgery': ['Arthroscopy'], 'Dental implant': ['Dental implant']}
