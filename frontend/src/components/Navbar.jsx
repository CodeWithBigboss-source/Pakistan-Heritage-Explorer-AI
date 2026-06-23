import { motion } from "framer-motion";
import { useNavigate } from "react-router-dom";

function Navbar() {
  const navigate = useNavigate();
  return (
    <motion.nav
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4 }}
      className="w-full py-5 px-6 md:px-10 flex items-center justify-between bg-background/95 backdrop-blur-sm border-b border-sand sticky top-0 z-50"
    >
      <span
        onClick={() => navigate("/")}
        className="font-heading text-lg md:text-xl text-darkbrown tracking-wide cursor-pointer hover:text-gold transition-colors"
      >
        Heritage Explorer AI
      </span>
      <span className="font-body text-xs md:text-sm text-accentblue hidden sm:block">
        Discover Pakistan
      </span>
    </motion.nav>
  );
}

export default Navbar;