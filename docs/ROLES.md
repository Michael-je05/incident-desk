# Gestion des rôles

L’application utilise le groupe Django **Incident Administrators** pour le rôle administrateur propre à l’espace incidents. La migration `0002_incident_administrators_group` crée ce groupe. Exécutez les migrations de l’application avant de gérer les rôles, en suivant la procédure de déploiement.

## Capacités

| Capacité | Utilisateur simple | Administrateur incidents |
|---|---:|---:|
| Créer un signalement | Oui | Oui |
| Voir ses propres signalements | Oui | Oui |
| Voir les signalements des autres comptes | Non | Oui |
| Supprimer un signalement | Non | Oui |
| Ouvrir le site Django `/admin/` | Non | Non, sauf droit `is_staff` distinct |

Un superutilisateur Django possède également les droits de l’espace incidents. Le rôle du groupe ne donne pas à lui seul accès au site Django `/admin/` : cela demande toujours le droit `is_staff`. Un compte ordinaire ne reçoit aucun privilège supplémentaire via les formulaires de l’application.

## Attribuer le rôle

1. Connectez-vous à `/admin/` avec un compte ayant déjà le droit Django `is_staff`.
2. Dans **Groups**, ouvrez **Incident Administrators**. Ajoutez le groupe s’il n’apparaît pas encore.
3. Dans **Users**, ouvrez le compte concerné et ajoutez-le à ce groupe.
4. Laissez décochés `Staff status` et `Superuser status` si ce compte doit seulement être administrateur dans l’application.

La liste et la page de détail vérifient le rôle côté serveur. Un utilisateur simple obtient une réponse 403 s’il tente d’ouvrir directement l’URL de suppression. La suppression est réalisée par formulaire POST protégé contre les requêtes CSRF et demande une confirmation sur une page dédiée.

Pour un utilisateur simple, créez un compte sans statut staff/superutilisateur et sans groupe `Incident Administrators`. L’application ne permet pas l’inscription publique.
