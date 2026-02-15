import pandas as pd
from bs4 import BeautifulSoup
import re

# ==============================================================================
# 1. DADOS (Copiado do HTML que você forneceu)
# ==============================================================================
HTML_CONTENT = """
<div class="bip-blog-wrap">
<h3>Congresso Internacional EB2026</h3>
<p><strong>Data:</strong> 20-22 jan<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Dermatologia</p>
<p><a href="https://www.debra-international.org/">Saiba mais</a></p>
<h3>2nd South Atlantic Forum on Osteoarthritis</h3>
<p><strong>Data:</strong> 27-28 fev<br><strong>Local:</strong> Centro de Convenções Rebouças - São Paulo (SP)<br><strong>Especialidade:</strong> Ortopedia</p>
<p><a href="https://sbot.org.br/eventos/2nd-south-atlantic-forum-on-osteoarthritis/">Saiba mais</a></p>
<h3>International Conference on Antiviral Strategies, Vaccines and Immunology</h3>
<p><strong>Data:</strong> 13 mar</p><p><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Infectologia</p>
<p><a href="https://www.wrfconference.com/event/index.php?id=100346971">Saiba mais</a></p>
<h3>XII Congresso Latinoamericano de Cuidados Paliativos e XI Congresso Brasileiro de Cuidados Paliativos</h3>
<p><strong>Data:</strong> 11-14 mar<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Cuidados Paliativos</p>
<p><a href="https://cuidadospaliativoslatam.com.br/site/ccp2026/sobre-sao-paulo">Saiba mais</a></p>
<h3>III Congresso Internacional de Tricologia, Medicina e Transplante Capilar</h3>
<p><strong>Data:</strong> 12-14 mar<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Dermatologia / Tricologia</p>
<p><a href="https://congressomedicinacapilar.com.br/">Saiba mais</a></p>
<h3>Congressos ASIME 2026</h3>
<p><strong>Data:</strong> 12-14 mar<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Medicina Estética / Integrativa / Dermatologia</p>
<p><a href="https://congressosasime.com.br/">Saiba mais</a></p>
<h3>IMCAS Americas 2026</h3>
<p><strong>Data:</strong> 13-15 mar<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Medicina Estética</p>
<p><a href="https://www.imcas.com/pt/imcas-americas-2026">Saiba mais</a></p>
<h3>11º Conexão Felicidade e Bem-Estar 2026</h3>
<p><strong>Data:</strong> 18-20 mar<br><strong>Local:</strong> Belo Horizonte (MG)<br><strong>Especialidade:</strong> Saúde mental / Bem-estar</p>
<p><a href="https://portalbelohorizonte.com.br/eventos/encontro/saude/11o-conexao-felicidade-e-bem-estar-2026">Saiba mais</a></p>
<h3>Congresso Mundial/Brasileiro/Paulista de Urgências e Emergências Pediátricas</h3>
<p><strong>Data:</strong> 25-28 mar<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Pediatria</p>
<p><a href="https://emergenciaspediatricas2026.com.br/">Saiba mais</a></p>
<h3>Congresso Clínica Psiquiátrica (CCP) - Ipq</h3>
<p><strong>Data:</strong> 26-28 mar<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Psiquiatria</p>
<p><a href="https://2026.clinicapsiquiatrica.org.br">Saiba mais</a></p>
<h3>20º CBCJ – Cirurgia do Joelho</h3>
<p><strong>Data:</strong> 9-11 abr<br><strong>Local:</strong> Campinas (SP)<br><strong>Especialidade:</strong> Ortopedia</p>
<p><a href="https://congressosbcj.com.br/">Saiba mais</a></p>
<h3>14º Congresso Paulista de Geriatria e Gerontologia</h3>
<p><strong>Data:</strong> 9-11 abr<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Geriatria</p>
<p><a href="https://www.gerp26.com.br/">Saiba mais</a></p>
<h3>VIII COMIN – Medicina Intensiva Neurológica</h3>
<p><strong>Data:</strong> 9 abr<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Neurologia Intensiva</p>
<p><a href="https://amib.entity.itarget.com.br/offers/1564/13">Saiba mais</a></p>
<h3>Congresso EURO BRAZIL 2026</h3>
<p><strong>Data:</strong> 10-11 abr<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Medicina Intensiva</p>
<p><a href="https://amib.entity.itarget.com.br/offers/1566/13">Saiba mais</a></p>
<h3>18ª ExpoEpi 2026 – Mostra Nacional de Epidemiologia</h3>
<p><strong>Data:</strong> 13-17 abr<br><strong>Local:</strong> Brasília (DF)<br><strong>Especialidade:</strong> Infectologia</p>
<p><a href="https://expoepi.aids.gov.br/trabalho">Saiba mais</a></p>
<h3>Congresso ABMFR – Medicina Física e Reabilitação</h3>
<p><strong>Data:</strong> 16-19 abr<br><strong>Local:</strong> Santos (SP)<br><strong>Especialidade:</strong> Reabilitação</p>
<p><a href="https://abmfr.com.br/congresso2026/">Saiba mais</a></p>
<h3>39º Congresso Norte-Nordeste de Coloproctologia</h3>
<p><strong>Data:</strong> 16-18 abr<br><strong>Local:</strong> Recife (PE)<br><strong>Especialidade:</strong> Coloproctologia</p>
<p><a href="https://coloproctologiape2026.com.br/">Saiba mais</a></p>
<h3>50th BRAVS Meeting Retina 2026</h3>
<p><strong>Data:</strong> 17-20 abr<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Oftalmologia</p>
<p><a href="https://sbrv.org/medico/congressos/50-bravs-meeting-retina-2026/">Saiba mais</a></p>
<h3>22º Congresso Brasileiro de Cirurgia do Tornozelo e Pé</h3>
<p><strong>Data:</strong> 18-21 abr<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Ortopedia</p>
<p><a href="https://congressoabtpe.com.br/">Saiba mais</a></p>
<h3>20º Congresso Brasileiro de Coluna (CSBC)</h3>
<p><strong>Data:</strong> 18-21 abr<br><strong>Local:</strong> Curitiba (PR)<br><strong>Especialidade:</strong> Ortopedia – Coluna</p>
<p><a href="https://csbc.coluna.com.br/">Saiba mais</a></p>
<h3>XIV Congresso Brasileiro de Oncologia Ortopédica (CBOO)</h3>
<p><strong>Data:</strong> 21-24 abr<br><strong>Local:</strong> Florianópolis (SC)<br><strong>Especialidade:</strong> Oncologia Ortopédica</p>
<p><a href="https://www.cboo2026.com/">Saiba mais</a></p>
<h3>COPA SAESP 2026 – Anestesiologia</h3>
<p><strong>Data:</strong> 23-26 abr<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Anestesiologia</p>
<p><a href="https://copa2026.saesp.org.br/">Saiba mais</a></p>
<h3>Congresso Cirurgia Ano 2026 (FUPEC)</h3>
<p><strong>Data:</strong> 30 abr - 2 maio<br><strong>Local:</strong> Belo Horizonte (MG)<br><strong>Especialidade:</strong> Cirurgia Geral</p>
<p><a href="https://fupec.org.br/congresso-cirurgia-ano-2026/">Saiba mais</a></p>
<h3>Jornada Paulista de Radiologia – JPR/SPR + RSNA</h3>
<p><strong>Data:</strong> 30 abr - 3 maio<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Radiologia</p>
<p><a href="https://jpr.org.br/">Saiba mais</a></p>
<h3>2º Congresso Alagoano de Medicina de Família e Comunidade</h3>
<p><strong>Data:</strong> 30-02 abr<br><strong>Local:</strong> Maceió (AL)<br><strong>Especialidade:</strong> Medicina da Família e Comunidade</p>
<p><a href="https://www.abefaco.org.br/2cbefc">Saiba mais</a></p>
<h3>36º Congresso Brasileiro de Cirurgia Dermatológica (CBCD 2026)</h3>
<p><strong>Data:</strong> 30-03 abr<br><strong>Local:</strong> Goiânia (GO)<br><strong>Especialidade:</strong> Dermatologia</p>
<p><a href="https://cbcd2026.com.br">Saiba mais</a></p>
<h3>43º Congresso SOCERJ</h3>
<p><strong>Data:</strong> 7-8 maio<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Cardiologia</p>
<p><a href="https://sbc.iweventos.com.br/socerj2026/home">Saiba mais</a></p>
<h3>Hospitalar 2026</h3>
<p><strong>Data:</strong> 19-22 maio<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Multiprofissional</p>
<p><a href="https://www.hospitalar.com/pt/home.html/">Saiba mais</a></p>
<h3>EBEP 2026 – Endocrinologia Pediátrica</h3>
<p><strong>Data:</strong> 21-23 maio<br><strong>Local:</strong> Brasília (DF)<br><strong>Especialidade:</strong> Endocrinologia Pediátrica</p>
<p><a href="https://www.endocrino.org.br/">Saiba mais</a></p>
<h3>16º Congresso Paulista de Diabetes e Metabolismo</h3>
<p><strong>Data:</strong> 21-23 maio<br><strong>Local:</strong> Ribeirão Preto (SP)<br><strong>Especialidade:</strong> Endocrinologia / Diabetes</p>
<p><a href="https://diabetes2026.com.br/">Saiba mais</a></p>
<h3>8º Congresso Brasileiro de Oftalmologia Pediátrica e Estrabismo</h3>
<p><strong>Data:</strong> 22-23 maio<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Oftalmologia Pediátrica</p>
<p><a href="https://www.congressosbopcbe.com.br/">Saiba mais</a></p>
<h3>Contox Belo Horizonte 2026</h3>
<p><strong>Data:</strong> 22-23 maio<br><strong>Local:</strong> Belo Horizonte (MG)<br><strong>Especialidade:</strong> Harmonização orofacial</p>
<p><a href="https://www.contox.com.br/contox-belo-horizonte/">Saiba mais</a></p>
<h3>Prevensul 2026</h3>
<p><strong>Data:</strong> 27-29 maio<br><strong>Local:</strong> Porto Alegre (RS)<br><strong>Especialidade:</strong> Saúde do Trabalho</p>
<p><a href="https://www.feiraprevensul.com.br/">Saiba mais</a></p>
<h3>63º Congresso Brasileiro de Ginecologia e Obstetrícia</h3>
<p><strong>Data:</strong> 27-30 maio<br><strong>Local:</strong> Belo Horizonte (MG)<br><strong>Especialidade:</strong> Ginecologia e Obstetrícia</p>
<p><a href="https://cbgo2026.com.br/">Saiba mais</a></p>
<h3>5º Congresso Brasileiro da Cannabis Medicinal</h3>
<p><strong>Data:</strong> 28-30 maio<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Medicina Canabinoide</p>
<p><a href="https://congressocannabis.com.br/">Saiba mais</a></p>
<h3>15º Congresso Gaúcho de Clínica Médica</h3>
<p><strong>Data:</strong> 28-30 maio<br><strong>Local:</strong> Rio Grande do Sul<br><strong>Especialidade:</strong> Clínica Médica</p>
<p><a href="https://clinicamedicars.com.br">Saiba mais</a></p>
<h3>20º Congresso Paranaense de Clínica Médica</h3>
<p><strong>Data:</strong> 29-30 maio<br><strong>Local:</strong> Paraná<br><strong>Especialidade:</strong> Clínica Médica</p>
<p><a href="https://www.sbcmpr.com.br/evento.php?evento=59">Saiba mais</a></p>
<h3>XXXIII CBTO – Trauma Ortopédico</h3>
<p><strong>Data:</strong> 4-6 jun<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Trauma Ortopédico</p>
<p><a href="https://www.traumaortopedico.med.br/inscricoes.php">Saiba mais</a></p>
<h3>Congress on Brain, Behavior and Emotions 2026</h3>
<p><strong>Data:</strong> 4-6 jun<br><strong>Local:</strong> Porto Alegre (RS)<br><strong>Especialidade:</strong> Psiquiatria e Neurologia</p>
<p><a href="https://braincongress.com.br">Saiba mais</a></p>
<h3>Congresso Norte–Nordeste de Geriatria e Gerontologia</h3>
<p><strong>Data:</strong> 4-6 jun<br><strong>Local:</strong> Belém (PA)<br><strong>Especialidade:</strong> Geriatria</p>
<p><a href="https://www.even3.com.br/connegg2026-601220/">Saiba mais</a></p>
<h3>X Infecto Rio 2026</h3>
<p><strong>Data:</strong> 10-12 jun<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Infectologia</p>
<p><a href="https://www.infectorio.com.br">Saiba mais</a></p>
<h3>4º Congresso Brasileiro de Medicina Geral da AMB</h3>
<p><strong>Data:</strong> 11-13 jun<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Medicina Geral</p>
<p><a href="https://www.cbmg.com.br/">Saiba mais</a></p>
<h3>XXIII Congresso Mineiro de Urologia</h3>
<p><strong>Data:</strong> 11-13 jun<br><strong>Local:</strong> Belo Horizonte (MG)<br><strong>Especialidade:</strong> Urologia</p>
<p><a href="https://portaldaurologia.org.br/novidades/agenda/xxiii-congresso-mineiro-de-urologia-l-xiii-jornada-mineira-de-uro-oncologia">Saiba mais</a></p>
<h3>Congresso Internacional de Uro-Oncologia 2026</h3>
<p><strong>Data:</strong> 15-18 abr<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Urologia</p>
<p><a href="https://congressourooncologia.com.br">Saiba mais</a></p>
<h3>AMWC Brazil 2026</h3>
<p><strong>Data:</strong> 17-19 jun<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Medicina Estética</p>
<p><a href="https://www.amwcbrazil.com.br">Saiba mais</a></p>
<h3>XVI Congresso Brasileiro de Ortopedia Pediátrica</h3>
<p><strong>Data:</strong> 17-20 jun<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Ortopedia Pediátrica</p>
<p><a href="https://www.cbop2026.com.br/">Saiba mais</a></p>
<h3>ONCO SOBRICE 2026</h3>
<p><strong>Data:</strong> 18-19 jun<br><strong>Local:</strong> Salvador (BA)<br><strong>Especialidade:</strong> Oncologia</p>
<p><a href="https://sobrice.org.br/onco-sobrice-2026-ja-tem-data-e-local-definidos/">Saiba mais</a></p>
<h3>GASTRÃO 2026</h3>
<p><strong>Data:</strong> 24-26 jun<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Gastroenterologia</p>
<p><a href="https://gastrao.org.br/gastrao2026">Saiba mais</a></p>
<h3>51º CBAC – Análises Clínicas</h3>
<p><strong>Data:</strong> 28 jun - 1 jul<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Análises Clínicas</p>
<p><a href="https://www.sbac.org.br/cbac/">Saiba mais</a></p>
<h3>88º Congresso da Sociedade Brasileira de Oftalmologia</h3>
<p><strong>Data:</strong> 2-4 jul<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Oftalmologia</p>
<p><a href="https://www.sbo2026.com.br/">Saiba mais</a></p>
<h3>Congresso Brasileiro de Insuficiência Cardíaca – DEIC 2026</h3>
<p><strong>Data:</strong> 2-4 jul<br><strong>Local:</strong> Porto Alegre (RS)<br><strong>Especialidade:</strong> Cardiologia</p>
<p><a href="https://sbc.iweventos.com.br/evento/deic2026/home">Saiba mais</a></p>
<h3>26ª Conferência Internacional sobre AIDS (AIDS 2026)</h3>
<p><strong>Data:</strong> 25-30 jul<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Infectologia / Saúde Pública</p>
<p><a href="https://www.iasociety.org/conferences/aids2026">Saiba mais</a></p>
<h3>Congresso SOLACI 2026 | SBHCI</h3>
<p><strong>Data:</strong> 29-30 jul<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Cardiologia Intervencionista</p>
<p><a href="https://www.sbhci.org.br/eventos/congresso-solaci-2026-%7C-sbhci">Saiba mais</a></p>
<h3>Congresso Mundial de Hidrocefalia 2026</h3>
<p><strong>Data:</strong> 31 jul - 3 ago<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Neurologia / Neurocirurgia</p>
<p><a href="https://hydrocephalus-meeting.com/">Saiba mais</a></p>
<h3>XXXVI Congresso Brasileiro de Neurocirurgia (SBN)</h3>
<p><strong>Data:</strong> 11-15 ago<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Neurocirurgia</p>
<p><a href="https://cbn2026.com.br/">Saiba mais</a></p>
<h3>12º BRADOO – Densitometria, Osteoporose e Osteometabolismo</h3>
<p><strong>Data:</strong> 12-15 ago<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Endocrinologia / Metabolismo Ósseo</p>
<p><a href="https://sbn.org.br/events/12o-bradoo-congresso-brasileiro-de-densitometria-osteoporose-e-osteometabolismo/">Saiba mais</a></p>
<h3>35º Congresso Brasileiro de Patologia</h3>
<p><strong>Data:</strong> 12-15 ago<br><strong>Local:</strong> Bahia (BA)<br><strong>Especialidade:</strong> Patologia</p>
<p><a href="https://congressodepatologia.org.br/">Saiba mais</a></p>
<h3>XXVII Congresso Brasileiro de Cirurgia e Traumatologia Bucomaxilofacial</h3>
<p><strong>Data:</strong> 26-28 ago<br><strong>Local:</strong> Natal (RN)<br><strong>Especialidade:</strong> Bucomaxilofacial</p>
<p><a href="https://congressocobrac.com.br/">Saiba mais</a></p>
<h3>31º Congresso Brasileiro de Endocrinologia e Metabologia</h3>
<p><strong>Data:</strong> 26-29 ago<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Endocrinologia</p>
<p><a href="https://www.cbem2026.com.br">Saiba mais</a></p>
<h3>46º Congresso Brasileiro de Cirurgia da Mão</h3>
<p><strong>Data:</strong> 27-29 ago<br><strong>Local:</strong> Curitiba (PR)<br><strong>Especialidade:</strong> Cirurgia da Mão</p>
<p><a href="https://www.cirurgiadamao.org.br/">Saiba mais</a></p>
<h3>XVI Congresso Brasileiro de Cirurgia de Ombro e Cotovelo</h3>
<p><strong>Data:</strong> 27-29 ago<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Ortopedia – Ombro e Cotovelo</p>
<p><a href="https://sbcoc.org.br/">Saiba mais</a></p>
<h3>43º Congresso Brasileiro de Reumatologia</h3>
<p><strong>Data:</strong> 2-5 set<br><strong>Local:</strong> Curitiba (PR)<br><strong>Especialidade:</strong> Reumatologia</p>
<p><a href="https://www.reumatologia.org.br/evento/54a-congresso-brasileiro-de-reumatologia-sbr-2026-curitiba/">Saiba mais</a></p>
<h3>CBO 2026, 70º Congresso Brasileiro de Oftalmologia</h3>
<p><strong>Data:</strong> 9-12 set<br><strong>Local:</strong> Salvador (BA)<br><strong>Especialidade:</strong> Oftalmologia</p>
<p><a href="https://cbo2026.com.br">Saiba mais</a></p>
<h3>79º Congresso Brasileiro de Dermatologia</h3>
<p><strong>Data:</strong> 10-12 set<br><strong>Local:</strong> Fortaleza (CE)<br><strong>Especialidade:</strong> Dermatologia</p>
<p><a href="https://eventos.sbd.org.br/79csbd/">Saiba mais</a></p>
<h3>XXXIII Congresso Brasileiro de Nefrologia 2026</h3>
<p><strong>Data:</strong> 16-19 set<br><strong>Local:</strong> Belo Horizonte (MG)<br><strong>Especialidade:</strong> Nefrologia</p>
<p><a href="https://www.sbn.org.br/">Saiba mais</a></p>
<h3>64º COBEM – Congresso Brasileiro de Educação Médica</h3>
<p><strong>Data:</strong> 17-20 set<br><strong>Local:</strong> Porto Alegre (RS)<br><strong>Especialidade:</strong> Educação Médica</p>
<p><a href="https://cobem.com.br/2026/">Saiba mais</a></p>
<h3>13º COGER – Geriatria e Gerontologia</h3>
<p><strong>Data:</strong> 18-19 set<br><strong>Local:</strong> Brasília (DF)<br><strong>Especialidade:</strong> Geriatria</p>
<p><a href="https://sbgg.org.br/eventos_sbgg/congresso-centro-oeste-de-geriatria-e-gerontologia/">Saiba mais</a></p>
<h3>CBR26 – Radiologia</h3>
<p><strong>Data:</strong> 17-19 set<br><strong>Local:</strong> Recife (PE)<br><strong>Especialidade:</strong> Radiologia</p>
<p><a href="https://cbr.org.br/cbr-educa/congresso-brasileiro-de-radiologia/">Saiba mais</a></p>
<h3>74º Congresso Brasileiro de Coloproctologia</h3>
<p><strong>Data:</strong> 24-26 set<br><strong>Local:</strong> Balneário Camboriú (SC)<br><strong>Especialidade:</strong> Coloproctologia</p>
<p><a href="https://coloprocto2026.com.br/">Saiba mais</a></p>
<h3>20th World Congress on Menopause 2026</h3>
<p><strong>Data:</strong> 30 set - 3 out<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Ginecologia / Menopausa</p>
<p><a href="https://imsrio2026.com/">Saiba mais</a></p>
<h3>XXXII Congresso Brasileiro de Neurologia</h3>
<p><strong>Data:</strong> 7-10 out<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Neurologia</p>
<p><a href="https://congressoabneuro2026.com.br/">Saiba mais</a></p>
<h3>81º Congresso Brasileiro de Cardiologia</h3>
<p><strong>Data:</strong> 8-10 out<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Cardiologia</p>
<p><a href="https://sbc.iweventos.com.br/evento/cardio2026/home">Saiba mais</a></p>
<h3>13º Congresso do Colégio Brasileiro de Cirurgia Plástica</h3>
<p><strong>Data:</strong> 9-11 out<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Cirurgia Plástica</p>
<p><a href="https://congressocbcp.com.br/">Saiba mais</a></p>
<h3>42º Congresso Brasileiro de Pediatria</h3>
<p><strong>Data:</strong> 13-17 out<br><strong>Local:</strong> Belo Horizonte (MG)<br><strong>Especialidade:</strong> Pediatria</p>
<p><a href="https://www.sbp.com.br/especiais/eventos/42cbp/">Saiba mais</a></p>
<h3>Congresso SBPT 2026</h3>
<p><strong>Data:</strong> 13-17 out<br><strong>Local:</strong> Natal (RN)<br><strong>Especialidade:</strong> Pneumologia</p>
<p><a href="https://sbpt.org.br/portal/eventos-sbpt/">Saiba mais</a></p>
<h3>30º Congresso Brasileiro de Ultrassonografia</h3>
<p><strong>Data:</strong> 14-17 out<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Ultrassonografia</p>
<p><a href="https://sbus.org.br/30o-congresso-brasileiro-de-ultrassonografia-da-sbus/">Saiba mais</a></p>
<h3>XLIII Congresso Brasileiro de Psiquiatria</h3>
<p><strong>Data:</strong> 28-31 out<br><strong>Local:</strong> São Paulo (SP)<br><strong>Especialidade:</strong> Psiquiatria</p>
<p><a href="https://cbpabp.org.br/informacoes-gerais/">Saiba mais</a></p>
<h3>XXVII Congresso Brasileiro de Oncologia Clínica</h3>
<p><strong>Data:</strong> 05-07 nov<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Oncologia</p>
<p><a href="https://sboc.org.br/eventos/item/xxvii-sociedade-brasileira-de-oncologia-clinica">Saiba mais</a></p>
<h3>Congresso Brasileiro de Medicina Intensiva (CBMI 2026)</h3>
<p><strong>Data:</strong> 12-14 nov<br><strong>Local:</strong> Recife (PE)<br><strong>Especialidade:</strong> Terapia Intensiva</p>
<p><a href="https://amib.entity.itarget.com.br/offers/1563/13">Saiba mais</a></p>
<h3>Congresso Brasileiro de Controle de Infecção</h3>
<p><strong>Data:</strong> 18-21 nov<br><strong>Local:</strong> Rio de Janeiro (RJ)<br><strong>Especialidade:</strong> Infectologia</p>
<p><a href="https://cih2026.com.br">Saiba mais</a></p>
<h3>58º Congresso Anual SBOT 2026</h3>
<p><strong>Data:</strong> 18-20 nov<br><strong>Local:</strong> Porto Alegre (RS)<br><strong>Especialidade:</strong> Ortopedia</p>
<p><a href="https://sbot.org.br/congresso/">Saiba mais</a></p>
<h3>SBAD 2026</h3>
<p><strong>Data:</strong> 19-21 nov<br><strong>Local:</strong> Fortaleza (CE)<br><strong>Especialidade:</strong> Gastroenterologia</p>
<p><a href="https://sbad2026.com.br">Saiba mais</a></p>
<h3>Congresso Brasileiro de Anestesiologia (CBA 2026)</h3>
<p><strong>Data:</strong> 26-29 nov<br><strong>Local:</strong> Fortaleza (CE)<br><strong>Especialidade:</strong> Anestesiologia</p>
<p><a href="https://cba2026.com.br/">Saiba mais</a></p>
</div>
"""

# ==============================================================================
# LÓGICA DE EXTRAÇÃO E CRIAÇÃO
# ==============================================================================

def extrair_dados_regex(html_string):
    soup = BeautifulSoup(html_string, "html.parser")
    eventos = []
    
    # Procura todos os H3
    titulos = soup.find_all("h3")
    
    for h3 in titulos:
        nome_evento = h3.get_text(" ", strip=True)
        if not nome_evento: continue

        item = {
            "evento": nome_evento,
            "data": "",
            "local": "",
            "tema": "",
            "link": ""
        }

        # Coleta texto de todo o bloco (até o próximo H3)
        texto_bloco = ""
        for irmao in h3.next_siblings:
            if irmao.name in ["h2", "h3", "hr"]:
                break
            if irmao.name == "p":
                # Tenta pegar link
                link_tag = irmao.find("a", href=True)
                if link_tag and not item["link"]:
                    item["link"] = link_tag["href"]
                
                # Adiciona texto para análise
                texto_bloco += " " + irmao.get_text(" ", strip=True)

        # Regex "guloso" para pegar o conteúdo exato
        # Pega tudo depois de 'Data:' até encontrar 'Local:', 'Especialidade:' ou fim da string
        match_data = re.search(r'Data:\s*(.+?)(?=\s*Local:|\s*Especialidade:|$)', texto_bloco, re.IGNORECASE)
        if match_data:
            item["data"] = match_data.group(1).strip()

        match_local = re.search(r'Local:\s*(.+?)(?=\s*Especialidade:|\s*Data:|$)', texto_bloco, re.IGNORECASE)
        if match_local:
            item["local"] = match_local.group(1).strip()

        match_tema = re.search(r'Especialidade:\s*(.+?)(?=\s*Local:|\s*Data:|$)', texto_bloco, re.IGNORECASE)
        if match_tema:
            item["tema"] = match_tema.group(1).strip()

        eventos.append(item)
    return eventos

def criar_excel(dados, nome_arquivo="Gestao_Congressos_2026.xlsx"):
    df_bruto = pd.DataFrame(dados)
    
    # DataFrame final
    df_final = pd.DataFrame()
    df_final["Status"] = ""       
    df_final["Responsável"] = ""  
    df_final["Congresso / Evento"] = df_bruto["evento"]
    df_final["Data do Evento"] = df_bruto["data"]
    df_final["Local"] = df_bruto["local"]
    df_final["Tema Principal"] = df_bruto["tema"]
    df_final["Prazo Submissão ⚠️"] = ""
    df_final["Formato Exigido"] = ""
    df_final["Modelo Produção"] = ""
    df_final["Link Oficial"] = df_bruto["link"]

    try:
        with pd.ExcelWriter(nome_arquivo, engine='xlsxwriter') as writer:
            df_final.to_excel(writer, index=False, sheet_name="Planejamento")
            
            workbook = writer.book
            worksheet = writer.sheets["Planejamento"]
            
            # --- ESTILOS ---
            header_fmt = workbook.add_format({
                'bold': True, 'text_wrap': True, 'valign': 'vcenter', 'align': 'center',
                'fg_color': '#10375C', 'font_color': '#FFFFFF', 'border': 1
            })
            text_fmt = workbook.add_format({'text_wrap': True, 'valign': 'top', 'align': 'left', 'border': 1})
            input_fmt = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1, 'bg_color': '#FFF8DC'}) # Creme

            # Formata Cabeçalho
            for col_num, value in enumerate(df_final.columns.values):
                worksheet.write(0, col_num, value, header_fmt)

            # Define largura e estilo das colunas
            worksheet.set_column('A:B', 20, input_fmt) # Status e Responsável
            worksheet.set_column('C:C', 45, text_fmt)  # Evento
            worksheet.set_column('D:D', 15, text_fmt)  # Data
            worksheet.set_column('E:F', 25, text_fmt)  # Local e Tema
            worksheet.set_column('G:I', 18, input_fmt) # Inputs manuais
            worksheet.set_column('J:J', 50, text_fmt)  # Link

            # --- APLICA VALIDAÇÃO DE DADOS (DROPDOWNS) ---
            num_linhas = len(df_final) + 1
            
            # Opções das listas
            lista_status = ["A Avaliar", "Selecionado", "Em Produção", "Submetido", "Aceito", "Rejeitado", "Concluído"]
            lista_responsaveis = ["Ligante 1", "Ligante 2", "Ligante 3", "Ligante 4", "Diretoria", "Todos"]

            # Aplica na Coluna A (Status) - Linhas 1 até final
            worksheet.data_validation(1, 0, num_linhas, 0, {
                'validate': 'list',
                'source': lista_status,
                'input_message': 'Selecione o Status',
                'error_message': 'Valor inválido'
            })

            # Aplica na Coluna B (Responsável) - Linhas 1 até final
            worksheet.data_validation(1, 1, num_linhas, 1, {
                'validate': 'list',
                'source': lista_responsaveis,
                'input_message': 'Selecione o Responsável',
                'error_message': 'Valor inválido'
            })

        print(f"✅ SUCESSO! Arquivo '{nome_arquivo}' gerado.")
        print(f"📊 {len(df_final)} congressos processados.")
        print("👉 Abra o Excel e clique nas células das colunas A e B para ver as opções.")

    except Exception as e:
        print(f"❌ Erro ao salvar: {e}")

if __name__ == "__main__":
    dados = extrair_dados_regex(HTML_CONTENT)
    if dados:
        criar_excel(dados)
    else:
        print("⚠️ Nenhum dado encontrado.")
        