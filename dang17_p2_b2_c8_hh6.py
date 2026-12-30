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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang17_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q', 'T'], 4)
    pN, pQ, pT, pP = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (5.0,0.3)--(5.0,2.9);\n'
        '\\coordinate (N) at (0.8,1.3);\n'
        '\\coordinate (Q) at (2.8,1.3);\n'
        '\\coordinate (T) at (5.0,1.3);\n'
        '\\coordinate (P) at (3.6,2.2);\n'
        '\\draw[line width=1pt, dashed] (0.4,1.3)--(5.4,1.3);\n'
        '\\draw[line width=1pt] (2.8,2.8)--(Q);\n'
        '\\draw[line width=1pt] (3.6,2.8)--(P);\n'
        '\\fill (N) circle (1.3pt) node[below left] {$%s$};\n'
        '\\fill (Q) circle (1.5pt) node[below] {$%s$};\n'
        '\\fill (T) circle (1.3pt) node[below right] {$%s$};\n'
        '\\fill (P) circle (1.5pt) node[right=2pt] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pN, pQ, pT, pP)
    noidungcauhoi = ('Trong thí nghiệm chiếu bóng (hình vẽ), đặt một ngọn nến tại $%s$, một quả lắc đồng hồ tại $%s$ sao cho bóng của quả lắc $%s$ hiện lên bức tường thẳng đứng tại điểm $%s$; đồng thời có một quả lắc khác treo tại vị trí $%s$ nằm phía trên đường truyền thẳng từ $%s$ đến $%s$.\\\\\n%s' % (pN, pQ, pQ, pT, pP, pN, pT, tikz))
    pair1 = (
        ('\\True Ba điểm $%s, %s, %s$ thẳng hàng và điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pN, pQ, pT, pQ, pN, pT),
         'Đúng. Vì ánh sáng truyền theo đường thẳng nên ngọn nến $%s$, quả lắc $%s$ và bóng của nó $%s$ cùng nằm trên một đường thẳng và $%s$ nằm giữa $%s, %s$.' % (pN, pQ, pT, pQ, pN, pT)),
        ('Ba điểm $%s, %s, %s$ thẳng hàng' % (pN, pP, pT),
         'Sai. Quả lắc $%s$ nằm phía trên, không thuộc đường thẳng $%s%s$ nên $%s, %s, %s$ không thẳng hàng.' % (pP, pN, pT, pN, pP, pT)),
    )
    pair2 = (
        ('\\True Bóng $%s$ thuộc tia $%s%s$ và hai tia $%s%s, %s%s$ trùng nhau' % (pT, pN, pQ, pN, pQ, pN, pT),
         'Đúng. Tia sáng từ $%s$ đi qua $%s$ kéo dài gặp tường tại $%s$, nên $%s$ thuộc tia $%s%s$ và tia $%s%s$ trùng với tia $%s%s$.' % (pN, pQ, pT, pT, pN, pQ, pN, pQ, pN, pT)),
        ('Hai tia $%s%s$ và $%s%s$ đối nhau' % (pQ, pN, pT, pN),
         'Sai. Hai tia $%s%s$ và $%s%s$ có hai gốc khác nhau ($%s \\ne %s$) nên không đối nhau.' % (pQ, pN, pT, pN, pQ, pT)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pQ, pN, pQ, pT),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ trên đường thẳng truyền sáng, nên tia $%s%s$ và tia $%s%s$ đối nhau.' % (pQ, pN, pT, pQ, pN, pQ, pT)),
        ('Ngọn nến $%s$ và bóng $%s$ nằm cùng phía đối với quả lắc $%s$' % (pN, pT, pQ),
         'Sai. Quả lắc $%s$ nằm giữa $%s$ và $%s$, nên $%s$ và $%s$ nằm khác phía đối với $%s$.' % (pQ, pN, pT, pN, pT, pQ)),
    )
    pair4 = (
        ('\\True Nếu chiếu thẳng từ $%s$ qua quả lắc $%s$, tia $%s%s$ cắt bức tường tại một điểm nằm phía trên điểm $%s$' % (pN, pP, pN, pP, pT),
         'Đúng. Vì $%s$ nằm cao hơn đường thẳng $%s%s$, nên tia $%s%s$ đi chếch lên trên và gặp bức tường tại một điểm ở phía trên điểm $%s$.' % (pP, pN, pT, pN, pP, pT)),
        ('Điểm $%s$ thuộc tia $%s%s$' % (pT, pQ, pN),
         'Sai. Tia $%s%s$ hướng về phía ngọn nến $%s$, còn bóng $%s$ nằm ở phía ngược lại, nên $%s$ không thuộc tia $%s%s$.' % (pQ, pN, pN, pT, pT, pQ, pN)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
