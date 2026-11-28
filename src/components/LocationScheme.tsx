export function LocationScheme() {
  return (
    <div className="location-scheme" aria-label="Схема ориентиров: ул. Советская, 93">
      <svg viewBox="0 0 460 170" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect width="460" height="170" fill="#251917" />
        {/* Улица Советская */}
        <path d="M18 118 H442" stroke="#533D38" strokeWidth="18" strokeLinecap="round" />
        <path d="M18 118 H442" stroke="#C9A18B" strokeOpacity="0.35" strokeDasharray="8 8" strokeWidth="1.5" />
        <text x="28" y="122" fill="#FBF6F1" fillOpacity="0.82" fontSize="11" fontFamily="Manrope, sans-serif" fontWeight="600">
          ул. Советская
        </text>

        {/* Ориентир: ТК Север */}
        <rect x="34" y="34" width="110" height="44" rx="6" fill="#3B2A26" stroke="rgba(251,246,241,0.16)" />
        <text x="89" y="54" textAnchor="middle" fill="#FBF6F1" fontSize="11.5" fontFamily="Manrope, sans-serif" fontWeight="700">
          ТК «Север»
        </text>
        <text x="89" y="69" textAnchor="middle" fill="#C9A18B" fontSize="9.5" fontFamily="Manrope, sans-serif">
          ориентир рядом
        </text>

        {/* Ориентир: СК Аляска */}
        <rect x="322" y="34" width="106" height="44" rx="6" fill="#3B2A26" stroke="rgba(251,246,241,0.16)" />
        <text x="375" y="54" textAnchor="middle" fill="#FBF6F1" fontSize="11.5" fontFamily="Manrope, sans-serif" fontWeight="700">
          СК «Аляска»
        </text>
        <text x="375" y="69" textAnchor="middle" fill="#C9A18B" fontSize="9.5" fontFamily="Manrope, sans-serif">
          ориентир рядом
        </text>

        {/* Здание Советская 93 */}
        <rect x="164" y="24" width="138" height="62" rx="8" fill="#B06B74" />
        <circle cx="184" cy="48" r="6" fill="#FBF6F1" />
        <text x="198" y="51" fill="#FBF6F1" fontSize="12.5" fontFamily="Manrope, sans-serif" fontWeight="700">
          Советская, 93
        </text>
        <text x="233" y="70" textAnchor="middle" fill="#FBF6F1" fillOpacity="0.92" fontSize="10.5" fontFamily="Manrope, sans-serif" fontWeight="600">
          Центр Здоровья · цоколь
        </text>
        <path d="M233 86 V108" stroke="#FBF6F1" strokeOpacity="0.55" strokeWidth="2" strokeDasharray="3 3" />
      </svg>
    </div>
  );
}
