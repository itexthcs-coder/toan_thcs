import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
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
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang4_p3_b2_c8_hh6(self):
    cfg = random.choice([1, 2, 3])
    if cfg == 1:
        n_xy = 4
        k_rays = 3
        p_ray = 3
        c_xy = int(sp.binomial(n_xy, 3))
        c_rays = k_rays * int(sp.binomial(p_ray, 3))
        ans = c_xy + c_rays
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (M) at (2.8,2.6);\n'
            '\\coordinate (A) at (1.0,0);\n'
            '\\coordinate (B) at (2.6,0);\n'
            '\\coordinate (C) at (4.2,0);\n'
            '\\coordinate (D) at (5.6,0);\n'
            '\\coordinate (E) at (1.9,1.3);\n'
            '\\coordinate (F) at (2.7,1.3);\n'
            '\\coordinate (G) at (3.5,1.3);\n'
            '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
            '\\draw[line width=1pt] (M)--(0.4,-0.87);\n'
            '\\draw[line width=1pt] (M)--(2.53,-0.87);\n'
            '\\draw[line width=1pt] (M)--(4.67,-0.87);\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[left] {$E$};\n'
            '\\fill (F) circle (1pt) node[left] {$F$};\n'
            '\\fill (G) circle (1pt) node[right] {$G$};\n'
            '\\node[left] at (0,0) {$x$};\n'
            '\\node[right] at (6.4,0) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        desc_rays = 'ba tia $MA, MB, MC$, trên mỗi tia đánh dấu thêm một điểm ($E, F, G$)'
        detail_rays = 'Trên mỗi tia $MA, MB, MC$ có $3$ điểm thẳng hàng nên có $3 \\cdot 1 = 3$ bộ ba điểm thẳng hàng.'
    elif cfg == 2:
        n_xy = 5
        k_rays = 3
        p_ray = 4
        c_xy = int(sp.binomial(n_xy, 3))
        c_rays = k_rays * int(sp.binomial(p_ray, 3))
        ans = c_xy + c_rays
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (M) at (3.2,2.8);\n'
            '\\coordinate (A) at (1.1,0);\n'
            '\\coordinate (B) at (2.2,0);\n'
            '\\coordinate (C) at (3.2,0);\n'
            '\\coordinate (D) at (4.3,0);\n'
            '\\coordinate (E) at (5.3,0);\n'
            '\\coordinate (P1) at (2.5,1.87);\n'
            '\\coordinate (P2) at (1.8,0.93);\n'
            '\\coordinate (Q1) at (3.2,1.87);\n'
            '\\coordinate (Q2) at (3.2,0.93);\n'
            '\\coordinate (R1) at (3.9,1.87);\n'
            '\\coordinate (R2) at (4.6,0.93);\n'
            '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
            '\\draw[line width=1pt] (M)--(0.5,-0.8);\n'
            '\\draw[line width=1pt] (M)--(3.2,-0.8);\n'
            '\\draw[line width=1pt] (M)--(5.9,-0.8);\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[below right] {$E$};\n'
            '\\fill (P1) circle (1pt) node[left] {$P_1$};\n'
            '\\fill (P2) circle (1pt) node[left] {$P_2$};\n'
            '\\fill (Q1) circle (1pt) node[left] {$Q_1$};\n'
            '\\fill (Q2) circle (1pt) node[left] {$Q_2$};\n'
            '\\fill (R1) circle (1pt) node[right] {$R_1$};\n'
            '\\fill (R2) circle (1pt) node[right] {$R_2$};\n'
            '\\node[left] at (0,0) {$x$};\n'
            '\\node[right] at (6.4,0) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        desc_rays = 'ba tia $MA, MC, ME$, trên mỗi tia đánh dấu thêm hai điểm nằm giữa $M$ và đường thẳng $xy$'
        detail_rays = 'Mỗi tia $MA, MC, ME$ đều chứa $4$ điểm thẳng hàng, nên mỗi tia cho $\\dfrac{4 \\cdot 3 \\cdot 2}{6} = 4$ bộ ba; cả $3$ tia cho $3 \\cdot 4 = 12$ bộ ba điểm thẳng hàng.'
    else:
        n_xy = 6
        k_rays = 4
        p_ray = 4
        c_xy = int(sp.binomial(n_xy, 3))
        c_rays = k_rays * int(sp.binomial(p_ray, 3))
        ans = c_xy + c_rays
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (M) at (3.5,2.8);\n'
            '\\coordinate (A1) at (0.8,0);\n'
            '\\coordinate (A2) at (1.9,0);\n'
            '\\coordinate (A3) at (3.0,0);\n'
            '\\coordinate (A4) at (4.0,0);\n'
            '\\coordinate (A5) at (5.1,0);\n'
            '\\coordinate (A6) at (6.2,0);\n'
            '\\draw[line width=1pt] (0,0)--(7.0,0);\n'
            '\\draw[line width=1pt] (M)--(0.13,-0.7);\n'
            '\\draw[line width=1pt] (M)--(2.88,-0.7);\n'
            '\\draw[line width=1pt] (M)--(4.13,-0.7);\n'
            '\\draw[line width=1pt] (M)--(6.88,-0.7);\n'
            '\\fill (M) circle (1pt) node[above] {$M$};\n'
            '\\fill (A1) circle (1pt) node[below left] {$A_1$};\n'
            '\\fill (A2) circle (1pt) node[below] {$A_2$};\n'
            '\\fill (A3) circle (1pt) node[below left] {$A_3$};\n'
            '\\fill (A4) circle (1pt) node[below right] {$A_4$};\n'
            '\\fill (A5) circle (1pt) node[below] {$A_5$};\n'
            '\\fill (A6) circle (1pt) node[below right] {$A_6$};\n'
            '\\fill (2.6,1.87) circle (1pt);\n'
            '\\fill (1.7,0.93) circle (1pt);\n'
            '\\fill (3.33,1.87) circle (1pt);\n'
            '\\fill (3.17,0.93) circle (1pt);\n'
            '\\fill (3.67,1.87) circle (1pt);\n'
            '\\fill (3.83,0.93) circle (1pt);\n'
            '\\fill (4.4,1.87) circle (1pt);\n'
            '\\fill (5.3,0.93) circle (1pt);\n'
            '\\node[left] at (0,0) {$x$};\n'
            '\\node[right] at (7.0,0) {$y$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        desc_rays = 'bốn tia $MA_1, MA_3, MA_4, MA_6$, trên mỗi tia đánh dấu thêm hai điểm nằm giữa $M$ và đường thẳng $xy$'
        detail_rays = 'Mỗi tia $MA_1, MA_3, MA_4, MA_6$ đều chứa $4$ điểm thẳng hàng, nên mỗi tia cho $4$ bộ ba; cả $4$ tia cho $4 \\cdot 4 = 16$ bộ ba điểm thẳng hàng.'
    kq_str = str(ans)
    noidungcauhoi = (
        'Quan sát hình vẽ dưới đây gồm đường thẳng $xy$ đi qua $%d$ điểm phân biệt và %s (biết rằng không có ba điểm nào ngoài các đường thẳng đã vẽ bị thẳng hàng). '
        'Hỏi trong số tất cả các điểm được chấm tròn trên hình vẽ, có bao nhiêu bộ ba điểm thẳng hàng (không phân biệt thứ tự)?\\\\\n%s'
    ) % (n_xy, desc_rays, tikz)
    loigiai = (
        '- Trên đường thẳng $xy$ có $%d$ điểm phân biệt nên số bộ ba điểm thẳng hàng thuộc $xy$ là: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba).\\\\\n'
        '- %s\\\\\n'
        'Vì không còn ba điểm nào khác thẳng hàng nên tổng số bộ ba điểm thẳng hàng trên hình là: $%d + %d = %d$ (bộ ba).'
    ) % (n_xy, n_xy, n_xy - 1, n_xy - 2, c_xy, detail_rays, c_xy, c_rays, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
