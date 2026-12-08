import React, { useRef } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import './ContinueWatching.css';
import { cardHover } from '../motion';
import { RESUME_URL, githubProjectsData } from '../data/constants';

import { ProfileType } from '../types';

interface ContinueWatchingProps {
  profile: ProfileType;
}

type Card = { title: string; imgSrc: string; link: string; external?: boolean };

const RESUME: Card = { title: "Resume", imgSrc: "/cards/resume.jpg", link: RESUME_URL, external: true };
const AI: Card = { title: "Agentic AI", imgSrc: "/cards/ai.jpg", link: "/projects" };
const SEARCH: Card = { title: "Search & Growth", imgSrc: "/cards/search.jpg", link: "/projects" };
const EDU: Card = { title: "Education", imgSrc: "/cards/education.jpg", link: "/work-experience" };
const CONTACT: Card = { title: "Contact Me", imgSrc: "/cards/contact.jpg", link: "/contact-me" };

const REPO = (name: string): Card => {
  const p = githubProjectsData.find(x => x.title === name)!;
  return { title: p.title, imgSrc: p.image, link: p.websiteUrl, external: true };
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
                <div className="pick-label">{pick.title}</div>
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
                <div className="pick-label">{pick.title}</div>
              </div>
            </MotionLink>
          ))}
        </motion.div>
      </div>
    </div>
  );
};

export default ContinueWatching;
