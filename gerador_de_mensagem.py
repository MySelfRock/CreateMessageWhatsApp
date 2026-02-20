import csv
import urllib.parse

def generate_whatsapp_links(csv_file, output_file):
    with open(csv_file, newline='', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)
        
        mensagem = '''Olá, {nome}! A paz de Jesus e o amor de Maria! 💙🙏

✨💍 É neste domingo! O nosso Encontro de Noivos está chegando! 💍✨

Será um momento único de graça, partilha e preparação espiritual para o sacramento do matrimônio.
Deus os convida a construir juntos uma casa firme, edificada sobre a Rocha que é Cristo! 🏠✝️

📅 Data: Amanhã
⏰ Chegada: 6h40
✝️ Início: 7h com a Santa Missa
📍 Local: Paróquia São Benedito do Alto da Ponte

Pedimos que cheguem pontualmente às 6h40, para que possamos acolhê-los com calma e iniciar esse dia abençoado da melhor forma. 🌅

💫 Preparem o coração!
O Senhor tem algo maravilhoso preparado para cada casal.
Será um dia para fortalecer o amor, renovar os propósitos e firmar o alicerce da vida a dois em Cristo.

Estamos ansiosos para viver este encontro com vocês! 💒
Com carinho e oração,
Equipe do Encontro de Noivos – Paróquia São Benedito do Alto da Ponte

🙏 “Todo aquele que ouve estas minhas palavras e as põe em prática é como o homem prudente que construiu sua casa sobre a rocha.” (Mt 7,24)'''
        
        with open(output_file, 'w', encoding='utf-8') as output:
            for row in reader:
                print(row)
                noiva, telefone1, noivo, telefone2 = row
                mensagem_noiva = urllib.parse.quote(mensagem.replace('{nome}', noiva))
                mensagem_noivo = urllib.parse.quote(mensagem.replace('{nome}', noivo))
                link_noiva = f"https://api.whatsapp.com/send?phone={telefone1}&text={mensagem_noiva}"
                link_noivo = f"https://api.whatsapp.com/send?phone={telefone2}&text={mensagem_noivo}"
                output.write(link_noiva + "\n\n" + link_noivo + "\n\n")

# Defina os arquivos de entrada e saída
csv_file = 'Noivos_26-10_2.csv'  # Nome do arquivo CSV
output_file = 'whatsapp_links.txt'  # Nome do arquivo de saída

# Chamada da função
generate_whatsapp_links(csv_file, output_file)
