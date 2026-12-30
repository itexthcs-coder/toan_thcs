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
def bt_dang14_p2_b3_c8_hh6(self):
    pts = random.sample(['M', 'N', 'P', 'Q', 'A', 'B'], 4)
    pM, pN, pP, pQ = pts
    p_len = random.choice([2, 3, 4])
    pm_len = random.choice([3, 4, 5])
    q_len = random.choice([2, 3, 4])
    qn_len = random.choice([4, 5, 6])
    om_len = p_len + pm_len
    on_len = q_len + qn_len
    pq_len = p_len + q_len
    mn_len = om_len + on_len
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy điểm $O$. Lấy điểm $%s$ thuộc tia $Ox$ với $O%s = %d\\text{ cm}$ và điểm $%s$ thuộc tia $Oy$ với $O%s = %d\\text{ cm}$. Lấy điểm $%s$ nằm giữa $O$ và $%s$ sao cho $O%s = %d\\text{ cm}$; lấy điểm $%s$ nằm giữa $O$ và $%s$ sao cho $O%s = %d\\text{ cm}$.' % (pM, pM, om_len, pN, pN, on_len, pP, pM, pP, p_len, pQ, pN, pQ, q_len))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pP, pM, pm_len),
         'Đúng. Vì $%s$ nằm giữa $O$ và $%s$ nên $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.' % (pP, pM, pP, pM, pM, pP, om_len, p_len, pm_len)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pP, pM, om_len + p_len),
         'Sai. Vì $%s$ nằm giữa $O$ và $%s$ nên $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.' % (pP, pM, pP, pM, pM, pP, om_len, p_len, pm_len)),
    )
    pair2 = (
        ('\\True Điểm $O$ nằm giữa hai điểm $%s$ và $%s$, suy ra $%s%s = %d\\text{ cm}$' % (pP, pQ, pP, pQ, pq_len),
         'Đúng. Vì $%s$ thuộc tia $Ox$ ($%s \\ne O$) và $%s$ thuộc tia đối $Oy$ ($%s \\ne O$) nên $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pP, pP, pQ, pQ, pP, pQ, pP, pQ, pP, pQ, p_len, q_len, pq_len)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pP, pQ, pq_len + 2),
         'Sai. Ta có $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pP, pQ, pP, pQ, p_len, q_len, pq_len)),
    )
    pair3 = (
        ('\\True $%s%s = %s%s + %s%s + %s%s = %d\\text{ cm}$' % (pM, pN, pM, pP, pP, pQ, pQ, pN, mn_len),
         'Đúng. Theo thứ tự từ phía $y$ sang phía $x$ là $%s, %s, O, %s, %s$, nên $%s%s = %s%s + %s%s + %s%s = %d + %d + %d = %d\\text{ (cm)}$ (bằng $O%s + O%s = %d + %d$).' % (pN, pQ, pP, pM, pM, pN, pM, pP, pP, pQ, pQ, pN, pm_len, pq_len, qn_len, mn_len, pM, pN, om_len, on_len)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $O$' % (pP, pQ),
         'Sai. Điểm $O$ nằm giữa $%s$ và $%s$, còn điểm $%s$ nằm giữa $O$ và $%s$ nên không thể nằm giữa $%s$ và $O$.' % (pQ, pP, pP, pM, pQ)),
    )
    pair4 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pP, pQ, pM),
         'Đúng. Từ thứ tự $%s, %s, O, %s, %s$ suy ra $%s$ nằm giữa $%s$ và $%s$ (và $%s%s = %s%s + %s%s = %d\\text{ cm}$).' % (pN, pQ, pP, pM, pP, pQ, pM, pQ, pM, pQ, pP, pP, pM, pq_len + pm_len)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pQ, pM, om_len - q_len),
         'Sai. Vì $O$ nằm giữa $%s$ và $%s$ nên $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pQ, pM, pQ, pM, pQ, pM, q_len, om_len, q_len + om_len)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
