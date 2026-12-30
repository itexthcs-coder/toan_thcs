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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang4_p3_b4_c8_hh6(self):
    pts = random.sample(['M', 'N', 'I', 'A', 'B'], 3)
    pM, pN, pI = pts
    om = random.choice([3, 4, 5, 6, 7])
    oi_10 = random.choice([15, 20, 25, 30, 35, 40])
    oi = Decimal(str(oi_10)) / Decimal('10')
    on = Decimal(str(om)) + 2 * oi
    mn = Decimal(str(om)) + on
    half_mn = mn / Decimal('2')
    s_oi = _fmt_dec(oi)
    s_on = _fmt_dec(on)
    s_mn = _fmt_dec(mn)
    s_half = _fmt_dec(half_mn)
    ask_on = random.choice([True, False])
    if ask_on:
        kq_str = s_on
        ask_txt = 'độ dài đoạn thẳng $O%s$' % pN
        loigiai = ('Vì $%s$ và $%s$ nằm trên hai tia đối nhau gốc $O$ nên $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = O%s + O%s$.\\\nGọi $O%s = x\\text{ (cm)}$. Khi đó $%s%s = %d + x$ nên trung điểm $%s$ cách $%s$ một khoảng $%s%s = \\dfrac{%d + x}{2}$.\\\nVì $%s$ thuộc tia $O%s$ nên $%s$ nằm giữa $O$ và $%s$, suy ra $O%s = O%s - %s%s = x - \\dfrac{%d + x}{2} = \\dfrac{x - %d}{2}$.\\\nTheo đề bài $\\dfrac{x - %d}{2} = %s$, suy ra $x - %d = %s$, vậy $O%s = %s\\text{ (cm)}$.' % (pM, pN, pM, pN, pM, pN, pM, pN, pN, pM, pN, om, pI, pN, pI, pN, om, pI, pN, pI, pN, pI, pN, pI, pN, om, om, om, s_oi, om, _fmt_dec(2 * oi), pN, s_on))
    else:
        kq_str = s_mn
        ask_txt = 'độ dài đoạn thẳng $%s%s$' % (pM, pN)
        loigiai = ('Vì $%s$ thuộc tia đối của tia $O%s$ (tức thuộc tia $O%s$) và $%s$ là trung điểm của $%s%s$ nên $%s$ nằm giữa $O$ và $%s$.\\\nDo đó $%s%s = %s%s = O%s + O%s = %d + %s = %s\\text{ (cm)}$.\\\nVậy $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.' % (pI, pM, pN, pI, pM, pN, pI, pN, pI, pN, pI, pM, pI, pM, om, s_oi, s_half, pM, pN, pI, pM, s_half, s_mn))
    noidungcauhoi = ('Cho điểm $%s$ trên tia $Ox$ sao cho $O%s = %d\\text{ cm}$ và điểm $%s$ nằm trên tia đối của tia $Ox$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Biết điểm $%s$ nằm trên tia đối của tia $Ox$ và $O%s = %s\\text{ cm}$. Tính %s (đơn vị: $\\text{cm}$).' % (pM, pM, om, pN, pI, pM, pN, pI, pI, s_oi, ask_txt))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
