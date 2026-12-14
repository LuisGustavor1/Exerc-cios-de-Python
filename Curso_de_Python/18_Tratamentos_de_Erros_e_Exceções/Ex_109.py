import urllib.request

try:
    site = urllib.request.urlopen('http://www.google.com')
except urllib.error.URLError:
    print('❌ Não foi possível acessar o Google. O site pode estar indisponível ou pode haver um problema na conexão com a internet.')
else:
    print('✅ Foi possível estabelecer conexão com o Google com sucesso!')