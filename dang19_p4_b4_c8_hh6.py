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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang19_p4_b4_c8_hh6(self):
    # Real-world 4: Vong quay mat troi (Van dung SGK tr.56)
    h_min = random.choice([4, 6, 8, 10])
    R = random.choice([24, 27, 30, 33])
    diam = 2 * R
    h_axis = h_min + R
    h_max = h_axis + R
    hp = Decimal(str(h_max + h_axis)) / Decimal('2')
    hq = Decimal(str(h_axis + h_min)) / Decimal('2')
    pq = Decimal(str(R))
    s_hp = _fmt_dec(hp)
    s_hq = _fmt_dec(hq)
    s_pq = _fmt_dec(pq)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.15, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,1.6) circle (1.2);\n'
        '\\fill (0,1.6) circle (1.4pt) node[right=2pt] {$O$};\n'
        '\\fill (0,2.2) circle (1.2pt) node[right=2pt] {$P$};\n'
        '\\fill (0,1.0) circle (1.2pt) node[left=2pt] {$Q$};\n'
        '\\fill (0,2.8) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (0,0.4) circle (1.2pt) node[above right=2pt] {$B$};\n'
        '\\draw[line width=1pt] (-1.4,0)--(1.6,0);\n'
        '\\draw[line width=1pt, dashed] (0,2.8)--(0,0);\n'
        '\\draw[line width=1pt] (-0.5,0)--(0,1.6)--(0.5,0);\n'
        '\\node[below] at (0,-0.05) {Mặt đất};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Một vòng quay mặt trời trong khu vui chơi (như hình vẽ) có điểm cao nhất $A$ ở độ cao $%d\\text{ m}$ và điểm thấp nhất $B$ ở độ cao $%d\\text{ m}$ so với mặt đất. Biết trục quay $O$ là trung điểm của đoạn thẳng thẳng đứng $AB$.\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính đường kính $AB$, bán kính $OA$ của vòng quay và độ cao của trục quay $O$ so với mặt đất.\n'
        '\\item Gọi $P$ và $Q$ lần lượt là trung điểm của các đoạn thẳng $OA$ và $OB$. Tính độ cao của các điểm $P, Q$ so với mặt đất và tính khoảng cách $PQ$.\n'
        '\\end{enumEX}'
    ) % (h_max, h_min, tikz)
    half_R = Decimal(str(R)) / Decimal('2')
    s_hR = _fmt_dec(half_R)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đường kính của vòng quay là: $AB = %d - %d = %d\\text{ (m)}$.\\\n'
        'Vì $O$ là trung điểm của $AB$ nên bán kính vòng quay là: $OA = OB = \\dfrac{%d}{2} = %d\\text{ (m)}$.\\\n'
        'Độ cao của trục quay $O$ so với mặt đất là: $%d + OB = %d + %d = %d\\text{ (m)}$.\n'
        '\\item Vì $P, Q$ lần lượt là trung điểm của $OA$ và $OB$ nên $OP = OQ = \\dfrac{%d}{2} = %s\\text{ (m)}$.\\\n'
        'Độ cao của điểm $P$ so với mặt đất là: $%d + OP = %d + %s = %s\\text{ (m)}$.\\\n'
        'Độ cao của điểm $Q$ so với mặt đất là: $%d - OQ = %d - %s = %s\\text{ (m)}$.\\\n'
        'Vì $O$ nằm giữa $P$ và $Q$ nên khoảng cách giữa $P$ và $Q$ là: $PQ = OP + OQ = %s + %s = %s\\text{ (m)}$ (chính bằng bán kính của vòng quay).\n'
        '\\end{enumEX}' % (h_max, h_min, diam, diam, R, h_min, h_min, R, h_axis, R, s_hR, h_axis, h_axis, s_hR, s_hp, h_axis, h_axis, s_hR, s_hq, s_hR, s_hR, s_pq)
    )
    return _p4_wrap(noidungcauhoi, loigiai)
