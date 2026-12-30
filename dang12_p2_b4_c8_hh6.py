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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang12_p2_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 3)
    pA, pB, pM = pts
    oa = random.choice([4, 6])
    ob = oa + random.choice([4, 6, 8])
    ab_same = ob - oa
    om_same = (oa + ob) // 2
    ab_opp = oa + ob
    km_opp = ab_opp // 2
    om_opp = abs(ob - km_opp)
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy điểm $O$. Lấy điểm $%s$ thuộc đường thẳng $xy$ sao cho $O%s = %d\\text{ cm}$ và điểm $%s$ thuộc đường thẳng $xy$ sao cho $O%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$.' % (pA, pA, oa, pB, pB, ob, pM, pA, pB))
    pair1 = (
        ('\\True Nếu $%s$ và $%s$ nằm cùng phía đối với $O$ thì độ dài đoạn thẳng $%s%s = %d\\text{ cm}$' % (pA, pB, pA, pB, ab_same),
         'Đúng. Khi $%s, %s$ cùng thuộc một tia gốc $O$, vì $O%s < O%s$ ($%d < %d$) nên $%s$ nằm giữa $O, %s$, suy ra $%s%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pB, pA, pB, oa, ob, pA, pB, pA, pB, ob, oa, ab_same)),
        ('Với mọi vị trí của $%s, %s$ trên đường thẳng $xy$, độ dài $%s%s$ luôn bằng $%d\\text{ cm}$' % (pA, pB, pA, pB, ab_opp),
         'Sai. Chỉ khi $%s, %s$ nằm khác phía đối với $O$ thì $%s%s = %d\\text{ cm}$; nếu cùng phía thì $%s%s = %d\\text{ cm}$.' % (pA, pB, pA, pB, ab_opp, pA, pB, ab_same)),
    )
    pair2 = (
        ('\\True Nếu $%s$ và $%s$ nằm khác phía đối với $O$ thì độ dài đoạn thẳng $%s%s = %d\\text{ cm}$' % (pA, pB, pA, pB, ab_opp),
         'Đúng. Khi $%s, %s$ thuộc hai tia đối nhau gốc $O$ thì $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pA, pB, pA, pB, pA, pB, pA, pB, oa, ob, ab_opp)),
        ('Nếu $%s$ và $%s$ nằm khác phía đối với $O$ thì độ dài $%s%s$ bằng $%d\\text{ cm}$' % (pA, pB, pM, pB, ab_opp),
         'Sai. Khi đó $%s%s = %d\\text{ cm}$ nên $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$.' % (pA, pB, ab_opp, pM, pB, ab_opp, km_opp)),
    )
    pair3 = (
        ('\\True Khi $%s$ và $%s$ nằm cùng phía đối với $O$ thì độ dài đoạn thẳng $O%s = %d\\text{ cm}$' % (pA, pB, pM, om_same),
         'Đúng. Khi đó $%s%s = %d\\text{ cm}$, $%s%s = \\dfrac{%d}{2} = %d\\text{ cm}$ và $%s$ nằm giữa $O, %s$ nên $O%s = O%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pA, pB, ab_same, pA, pM, ab_same, ab_same // 2, pA, pM, pM, pA, pA, pM, oa, ab_same // 2, om_same)),
        ('Khi $%s$ và $%s$ nằm cùng phía đối với $O$ thì độ dài đoạn thẳng $O%s = %d\\text{ cm}$' % (pA, pB, pM, ab_same // 2),
         'Sai. Ta có $O%s = O%s + %s%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pA, pA, pM, oa, ab_same // 2, om_same)),
    )
    pair4 = (
        ('\\True Khi $%s$ và $%s$ nằm khác phía đối với $O$ thì độ dài đoạn thẳng $O%s = %d\\text{ cm}$' % (pA, pB, pM, om_opp),
         'Đúng. Khi $O$ nằm giữa $%s, %s$ thì $%s%s = %d\\text{ cm}$. Trên tia $O%s$, vì $%s%s = %d\\text{ cm} < %d\\text{ cm} = O%s$ nên $%s$ nằm giữa $O$ và $%s$, suy ra $O%s = %d - %d = %d\\text{ (cm)}$.' % (pA, pB, pB, pM, km_opp, pB, pB, pM, km_opp, ob, pB, pM, pB, pM, ob, km_opp, om_opp)),
        ('Trong cả hai trường hợp (cùng phía hay khác phía đối với $O$), độ dài $O%s$ nhận cùng một giá trị' % pM,
         'Sai. Khi cùng phía $O%s = %d\\text{ cm}$, còn khi khác phía $O%s = %d\\text{ cm}$ (hai giá trị khác nhau).' % (pM, om_same, pM, om_opp)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
