import React, { useRef } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import './ContinueWatching.css';
import './posterCards.css';
import { cardHover } from '../motion';
import { RESUME_URL, githubProjectsData } from '../data/constants';

import { ProfileType } from '../types';

interface ContinueWatchingProps {
  profile: ProfileType;
}

type Card = { title: string; sub?: string; imgSrc: string; link: string; external?: boolean };

const RESUME: Card = { title: "Resume", sub: "PDF · one page", imgSrc: "/cards/resume.jpg", link: RESUME_URL, external: true };
const AI: Card = { title: "Agentic AI", sub: "Adobe Experience Platform", imgSrc: "/cards/ai.jpg", link: "/projects" };
const SEARCH: Card = { title: "Search & Growth", sub: "Flipkart", imgSrc: "/cards/search.jpg", link: "/projects" };
const EDU: Card = { title: "Education", sub: "Pace University · GTU", imgSrc: "/cards/education.jpg", link: "/work-experience" };
const CONTACT: Card = { title: "Contact Me", sub: "Let's talk product", imgSrc: "/cards/contact.jpg", link: "/contact-me" };

const REPO = (name: string): Card => {
  const p = githubProjectsData.find(x => x.title === name)!;
  return { title: p.title, sub: p.category, imgSrc: p.image, link: p.websiteUrl, external: true };
};

const continueWatchingConfig: Record<ProfileType, Card[]> = {
  Recruiter: [RESUME, EDU, AI, SEARCH, REPO('falsehit'), CONTACT],
  'Hiring Manager': [AI, SEARCH, REPO('fantrap'), RESUME, EDU, CONTACT],
  Engineer: [REPO('falsehit'), REPO('fantrap'), REPO('rowseal'), REPO('killpoint'), REPO('icetidy'), AI, RESUME],
  Stalker: [EDU, REPO('levelworth'), SEARCH, AI, CONTACT, RESUME],
};

const ContinueWatching: React.FC<ContinueWatchingProps> = ({ profile }) => {
  const continueWatching = continueWatchingConfig[profile];
  const constraintsRef = useRef<HTMLDivElement>(null);
  const MotionLink = motion.create(Link);

  return (
    <div className="continue-watching-row">
      <h2 className="row-title">Continue Watching for {profile}</h2>
      <div className="card-row-viewport" ref={constraintsRef}>
        <motion.div className="card-row">
          {continueWatching.map((pick, index) => pick.external ? (
            <motion.a
              href={pick.link}
              target="_blank"
              rel="noopener noreferrer"
              key={index}
              className="pick-card"
              {...cardHover}
            >
              <img src={pick.imgSrc} alt={pick.title} className="pick-image" draggable={false} />
              <div className="overlay">
                <div className="pick-label">{pick.title}{pick.sub && <span className="pick-sub">{pick.sub}</span>}</div>
              </div>
            </motion.a>
          ) : (
            <MotionLink
              to={pick.link}
              key={index}
              className="pick-card"
              {...cardHover}
            >
              <img src={pick.imgSrc} alt={pick.title} className="pick-image" draggable={false} />
              <div className="overlay">
                <div className="pick-label">{pick.title}{pick.sub && <span className="pick-sub">{pick.sub}</span>}</div>
              </div>
            </MotionLink>
          ))}
        </motion.div>
      </div>
    </div>
  );
};

export default ContinueWatching;
