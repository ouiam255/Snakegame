import pygame, sys, random

# Initialisation
pygame.init()
taille_case = 20
largeur, hauteur = 600, 400
ecran = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# Couleurs
NOIR = (0, 0, 0)
VERT = (0, 200, 0)
ROUGE = (200, 0, 0)

# Serpent et pomme
serpent = [(100, 100), (80, 100), (60, 100)]
direction = (20, 0)
pomme = (random.randrange(0, largeur, taille_case),
         random.randrange(0, hauteur, taille_case))
score = 0

# Boucle du jeu
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, 20):
                direction = (0, -20)
            elif event.key == pygame.K_DOWN and direction != (0, -20):
                direction = (0, 20)
            elif event.key == pygame.K_LEFT and direction != (20, 0):
                direction = (-20, 0)
            elif event.key == pygame.K_RIGHT and direction != (-20, 0):
                direction = (20, 0)

    # Déplacement
    nouvelle_tete = (serpent[0][0] + direction[0], serpent[0][1] + direction[1])
    serpent.insert(0, nouvelle_tete)

    # Vérifier si mange pomme
    if nouvelle_tete == pomme:
        score += 1
        pomme = (random.randrange(0, largeur, taille_case),
                 random.randrange(0, hauteur, taille_case))
    else:
        serpent.pop()

    # Collision mur ou corps
    if (nouvelle_tete[0] < 0 or nouvelle_tete[0] >= largeur or
        nouvelle_tete[1] < 0 or nouvelle_tete[1] >= hauteur or
        nouvelle_tete in serpent[1:]):
        break  # Game over

    # Affichage
    ecran.fill(NOIR)
    for bloc in serpent:
        pygame.draw.rect(ecran, VERT, (*bloc, taille_case, taille_case))
    pygame.draw.rect(ecran, ROUGE, (*pomme, taille_case, taille_case))
    texte = font.render(f"Score : {score}", True, (255, 255, 255))
    ecran.blit(texte, (10, 10))
    pygame.display.flip()
    clock.tick(10)  # vitesse du jeu

# Fin du jeu
ecran.fill(NOIR)
texte = font.render(f"Game Over ! Score : {score}", True, (255, 255, 255))
ecran.blit(texte, (largeur//2 - 120, hauteur//2 - 20))
pygame.display.flip()
pygame.time.wait(3000)
pygame.quit()
