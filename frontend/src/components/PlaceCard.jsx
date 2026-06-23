import { motion } from "framer-motion";
import { useNavigate } from "react-router-dom";

function PlaceCard({ place }) {
  const navigate = useNavigate();
  const imageSrc = place.image_urls?.[0] || "/assets/images/placeholder.jpg";

  return (
    <motion.div
      whileHover={{ y: -6 }}
      transition={{ duration: 0.25 }}
      className="bg-white rounded-2xl overflow-hidden shadow-md hover:shadow-xl border border-sand/50 flex flex-col"
    >
      <img
        src={imageSrc}
        alt={place.name}
        className="w-full h-48 object-cover"
        onError={(e) => { e.target.src = "/assets/images/placeholder.jpg"; }}
      />
      <div className="p-5 flex flex-col flex-grow">
        <h3 className="font-heading text-lg text-darkbrown mb-1">{place.name}</h3>
        <p className="text-sm text-accentblue mb-2">{place.city}</p>
        <p className="font-body text-sm text-gray-600 flex-grow line-clamp-3">
          {place.description}
        </p>
        <button
          onClick={() => navigate(`/place/${place.slug}`)}
          className="mt-4 self-start px-4 py-2 bg-gold text-white rounded-lg text-sm font-medium hover:bg-darkbrown transition-colors"
        >
          Explore
        </button>
      </div>
    </motion.div>
  );
}

export default PlaceCard;