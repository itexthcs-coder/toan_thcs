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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang4_p1_b4_c8_hh6(self):
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.6cm, line width=0.5pt] (0,0) grid (5.4,2.4);\n'
        '\\coordinate (A) at (0,0.6);\n'
        '\\coordinate (I) at (0.6,1.2);\n'
        '\\coordinate (B) at (1.2,1.8);\n'
        '\\coordinate (C) at (1.2,0.0);\n'
        '\\coordinate (J) at (1.8,0.0);\n'
        '\\coordinate (D) at (3.6,0.0);\n'
        '\\coordinate (E) at (3.0,1.8);\n'
        '\\coordinate (K) at (4.2,0.6);\n'
        '\\coordinate (F) at (4.8,0.0);\n'
        '\\draw[line width=1.2pt] (A)--(B) (C)--(D) (E)--(F);\n'
        '\\fill (A) circle (1.3pt) node[left] {$A$};\n'
        '\\fill (I) circle (1.3pt) node[above left=1pt] {$I$};\n'
        '\\fill (B) circle (1.3pt) node[above] {$B$};\n'
        '\\fill (C) circle (1.3pt) node[below] {$C$};\n'
        '\\fill (J) circle (1.3pt) node[below] {$J$};\n'
        '\\fill (D) circle (1.3pt) node[below] {$D$};\n'
        '\\fill (E) circle (1.3pt) node[above] {$E$};\n'
        '\\fill (K) circle (1.3pt) node[above right=1pt] {$K$};\n'
        '\\fill (F) circle (1.3pt) node[below] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    mode = random.choice(['is_mid', 'not_mid'])
    if mode == 'is_mid':
        noidungcauhoi = ('Quan sát các điểm $I, J, K$ trên lưới ô vuông dưới đây. Khẳng định nào sau đây đúng?\\\\\n%s' % tikz)
        da = 'Điểm $I$ là trung điểm của đoạn thẳng $AB$'
        ds = [
            'Điểm $J$ là trung điểm của đoạn thẳng $CD$',
            'Điểm $K$ là trung điểm của đoạn thẳng $EF$',
            'Cả ba điểm $I, J, K$ đều là trung điểm của ba đoạn thẳng tương ứng',
        ]
        loigiai = ('Quan sát lưới ô vuông:\\\\\n- Điểm $I$ nằm giữa $A$ và $B$, chia $AB$ thành hai đường chéo ô vuông bằng nhau ($1$ đường chéo mỗi bên), nên $I$ là trung điểm của $AB$.\\\\\n- Điểm $J$ cách $C$ $1$ cạnh ô vuông nhưng cách $D$ $3$ cạnh ô vuông ($JC < JD$) nên $J$ không là trung điểm $CD$.\\\\\n- Điểm $K$ chia $EF$ thành một bên $2$ đường chéo ô vuông ($EK$) và một bên $1$ đường chéo ô vuông ($KF$), nên $K$ không là trung điểm $EF$.')
    else:
        noidungcauhoi = ('Quan sát các điểm $I, J, K$ trên lưới ô vuông dưới đây. Những điểm nào \\textbf{không phải} là trung điểm của đoạn thẳng tương ứng chứa nó?\\\\\n%s' % tikz)
        da = 'Điểm $J$ và điểm $K$'
        ds = [
            'Chỉ có điểm $J$',
            'Chỉ có điểm $I$',
            'Điểm $I$ và điểm $J$',
        ]
        loigiai = ('Điểm $I$ nằm chính giữa $AB$ ($IA = IB$); còn $JC < JD$ ($1$ đơn vị $< 3$ đơn vị) và $KE > KF$ ($2$ đường chéo ô $> 1$ đường chéo ô) nên $J$ và $K$ không phải là trung điểm của $CD$ và $EF$.')
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
