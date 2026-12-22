# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 12:40:00 2024

@author: Pham Ngoc Chien
"""

import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac, Fraction
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from collections import Counter
from random import sample

def fmt_p(n):
    if n < 0:
        return "(%s)" % n
    return str(n)

def bt_dang17_p2_b4_c3_ds6(self):
    # Rings: 10, 7, 3, -1, -3
    scores = [10, 7, 3, -1, -3]
    n_darts = random.choice([5, 6])

    def rand_counts(total):
        c = [0, 0, 0, 0, 0]
        for _ in range(total):
            c[random.randint(0, 4)] += 1
        return c

    while True:
        an = rand_counts(n_darts)
        binh = rand_counts(n_darts)
        cuong = rand_counts(n_darts)
        s_an = sum(c * s for c, s in zip(an, scores))
        s_binh = sum(c * s for c, s in zip(binh, scores))
        s_cuong = sum(c * s for c, s in zip(cuong, scores))
        if len({s_an, s_binh, s_cuong}) == 3 and (s_an + s_binh + s_cuong) > 0:
            break

    best_score = max(s_an, s_binh, s_cuong)
    best_name = "An" if s_an == best_score else ("Bình" if s_binh == best_score else "Cường")
    min_s = min(s_an, s_binh, s_cuong)
    min_name = "An" if s_an == min_s else ("Bình" if s_binh == min_s else "Cường")
    not_min_name, not_min_s = random.choice([p for p in [("An", s_an), ("Bình", s_binh), ("Cường", s_cuong)] if p[0] != min_name])

    tbl = (
        "\\begin{center}\n"
        "\\begin{tabular}{|l|c|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Vòng} & $10$ điểm & $7$ điểm & $3$ điểm & $-1$ điểm & $-3$ điểm \\\\\n"
        "\\hline\n"
        "An & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "Bình & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "Cường & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        % tuple(an + binh + cuong)
    )
    noidungcauhoi = "Ba bạn An, Bình, Cường chơi ném tiêu với bia gồm năm vòng $10; 7; 3; -1; -3$ điểm. Kết quả số lần ném trúng mỗi vòng của ba bạn được ghi lại trong bảng sau:\n" + tbl
    list_nb = [
        ("\\True Tổng số điểm đạt được của bạn An là $%s$ điểm" % s_an,
         "Điểm của An là: $%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s$ (điểm)." % (an[0], an[1], an[2], an[3], an[4], s_an)),
        ("Tổng số điểm đạt được của bạn An là $%s$ điểm" % (s_an + 6),
         "Sai vì điểm của An là $%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s$ (điểm)." % (an[0], an[1], an[2], an[3], an[4], s_an))
    ]
    list_th = [
        ("\\True Tổng số điểm đạt được của bạn Bình là $%s$ điểm" % s_binh,
         "Điểm của Bình là: $%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s$ (điểm)." % (binh[0], binh[1], binh[2], binh[3], binh[4], s_binh)),
        ("Tổng số điểm của bạn Cường là $%s$ điểm" % (s_cuong + 4),
         "Sai vì điểm của Cường là $%s \\cdot 10 + %s \\cdot 7 + %s \\cdot 3 + %s \\cdot (-1) + %s \\cdot (-3) = %s$ (điểm)." % (cuong[0], cuong[1], cuong[2], cuong[3], cuong[4], s_cuong))
    ]
    list_vd = [
        ("\\True Trong ba bạn, bạn %s đạt điểm cao nhất với $%s$ điểm" % (best_name, best_score),
         "So sánh điểm: An được $%s$, Bình được $%s$, Cường được $%s$. Vậy %s cao điểm nhất." % (s_an, s_binh, s_cuong, best_name)),
        ("Trong ba bạn, bạn %s đạt ít điểm nhất" % not_min_name,
         "Sai vì %s được $%s$ điểm, còn %s mới là người ít điểm nhất với $%s$ điểm." % (not_min_name, not_min_s, min_name, min_s))
    ]
    list_vdc = [
        ("\\True Chênh lệch giữa bạn có điểm cao nhất và bạn có điểm thấp nhất là $%s$ điểm" % (best_score - min_s),
         "Chênh lệch điểm là $%s - %s = %s$ (điểm)." % (best_score, fmt_p(min_s), best_score - min_s)),
        ("Tổng số điểm của cả ba bạn là số nguyên âm",
         "Sai vì $%s + %s + %s = %s > 0$." % (fmt_p(s_an), fmt_p(s_binh), fmt_p(s_cuong), s_an + s_binh + s_cuong))
    ]

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        c_nb = random.choice(list_nb)
        c_th = random.choice(list_th)
        c_vd = random.choice(list_vd)
        c_vdc = random.choice(list_vdc)
        answers = [c_nb[0], c_th[0], c_vd[0], c_vdc[0]]
        if 1 <= count_true_answers(answers) <= 3:
            break

    solutions = [c_nb[1], c_th[1], c_vd[1], c_vdc[1]]
    combined = list(zip(answers, solutions))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers[0]) + '}\n'
        '{' + str(shuffled_answers[1]) + '}\n'
        '{' + str(shuffled_answers[2]) + '}\n'
        '{' + str(shuffled_answers[3]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions[0]) + '\n'
        '\\item ' + str(shuffled_solutions[1]) + '\n'
        '\\item ' + str(shuffled_solutions[2]) + '\n'
        '\\item ' + str(shuffled_solutions[3]) + '\n'
        '\\end{enumEX}\n'
        '} \n'
        '\\end{ex}\n'
        '\\end{minipage} \n\n'
    )
    return content
