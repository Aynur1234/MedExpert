# Tədris nümunəsi; tibbi diaqnoz üçün deyil.
knowledge_base = {
    'Qrip': set(['qızdırma', 'öskürək', 'əzələ ağrısı', 'halsızlıq']),
    'Soyuqdəymə': set(['burun axması', 'asqırma', 'boğaz ağrısı']),
    'Miqren': set(['baş ağrısı', 'ürəkbulanma', 'işığa həssaslıq']),
    'Allergik rinit': set(['asqırma', 'göz qaşınması', 'burun axması']),
    'Bronxit': set(['öskürək', 'bəlğəm', 'halsızlıq']),
    'Sinusit': set(['burun tutulması', 'üz ağrısı', 'baş ağrısı']),
    'Qastroenterit': set(['ishal', 'qusma', 'qarın ağrısı']),
    'Faringit': set(['boğaz ağrısı', 'udqunma zamanı ağrı', 'qızdırma']),
    'Astma': set(['nəfəs darlığı', 'xırıltılı tənəffüs', 'öskürək']),
    'Anemiya': set(['halsızlıq', 'başgicəllənmə', 'solğunluq']),
    'Qastrit': set(['mədənin üst hissəsində ağrı', 'ürəkbulanma', 'köp']),
    'Konyunktivit': set(['göz qızartısı', 'göz sulanması', 'gözdən ifrazat']),
    'Otit': set(['qulaq ağrısı', 'eşitmənin zəifləməsi', 'qızdırma']),
    'Sistit': set(['tez-tez sidiyə getmə', 'sidik zamanı yanma', 'qarnın aşağı hissəsində ağrı']),
    'Dermatit': set(['dəri qaşınması', 'dəri qızartısı', 'səpki']),
}

rules = [{"if": symptoms, "then": disease} for disease, symptoms in knowledge_base.items()]
all_symptoms = sorted(set().union(*knowledge_base.values()))

# İnterfeys üçün kateqoriyalar; ilkin xəstəlik qaydaları dəyişdirilməyib.
categories = {
    'Ümumi əlamətlər': ['qızdırma','halsızlıq','əzələ ağrısı','solğunluq'],
    'Tənəffüs və LOR': ['öskürək','burun axması','asqırma','boğaz ağrısı','bəlğəm','burun tutulması','üz ağrısı','udqunma zamanı ağrı','nəfəs darlığı','xırıltılı tənəffüs','qulaq ağrısı','eşitmənin zəifləməsi'],
    'Həzm sistemi': ['ürəkbulanma','ishal','qusma','qarın ağrısı','mədənin üst hissəsində ağrı','köp'],
    'Sinir sistemi': ['baş ağrısı','işığa həssaslıq','başgicəllənmə'],
    'Göz əlamətləri': ['göz qaşınması','göz qızartısı','göz sulanması','gözdən ifrazat'],
    'Sidik sistemi': ['tez-tez sidiyə getmə','sidik zamanı yanma','qarnın aşağı hissəsində ağrı'],
    'Dəri əlamətləri': ['dəri qaşınması','dəri qızartısı','səpki'],
}

# Əlavə tədris qaydaları: klinik olaraq təsdiqlənmiş model deyil.
additional_symptoms = {
 'Qrip': ['üşütmə','tərləmə','baş ağrısı','oynaq ağrısı','iştahasızlıq'],
 'Soyuqdəymə': ['burun tutulması','yüngül öskürək','səs tutulması'],
 'Miqren': ['səsə həssaslıq','qusma','görmədə işıq çaxmaları','döyünən baş ağrısı'],
 'Allergik rinit': ['burun qaşınması','göz sulanması','burun tutulması'],
 'Bronxit': ['sinədə narahatlıq','xırıltılı tənəffüs','nəfəs darlığı'],
 'Sinusit': ['qoxubilmənin azalması','qalın burun ifrazatı','alında təzyiq','diş ağrısı'],
 'Qastroenterit': ['ürəkbulanma','iştahasızlıq','qarında spazm','susuzluq'],
 'Faringit': ['boyunda limfa düyünlərinin şişməsi','boğazda qızartı','səs tutulması'],
 'Astma': ['sinədə sıxılma','gecə öskürəyi'],
 'Anemiya': ['tez yorulma','ürəkdöyünmə','nəfəs darlığı','əl və ayaqların soyuqluğu'],
 'Qastrit': ['tez doyma','iştahasızlıq','qusma','mədədə yanma'],
 'Konyunktivit': ['gözdə yanma','gözdə yad cisim hissi','göz qapaqlarının yapışması'],
 'Otit': ['qulaqda dolğunluq','qulaqdan ifrazat'],
 'Sistit': ['təcili sidiyə getmə hissi','bulanıq sidik','sidikdə qan'],
 'Dermatit': ['dəri quruluğu','dərinin qabıqlanması','dəridə çatlar','dəridə şişkinlik','dəridə sulu qabarcıqlar'],
}
for disease, extra in additional_symptoms.items():
    knowledge_base[disease].update(extra)
rules = [{'if': symptoms, 'then': disease} for disease, symptoms in knowledge_base.items()]
all_symptoms = sorted(set().union(*knowledge_base.values()))
