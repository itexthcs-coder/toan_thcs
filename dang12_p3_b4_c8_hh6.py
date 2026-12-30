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


def bt_dang12_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 3)
    pA, pB, pM = pts
    oa_10 = random.choice([15, 20, 25, 30])
    diff_10 = random.choice([20, 30, 40, 50])
    oa = Decimal(str(oa_10)) / Decimal('10')
    ob = oa + Decimal(str(diff_10)) / Decimal('10')
    om_same = (oa + ob) / Decimal('2')
    om_opp = (ob - oa) / Decimal('2')
    ask_sum = random.choice([True, False])
    s_oa = _fmt_dec(oa)
    s_ob = _fmt_dec(ob)
    s_same = _fmt_dec(om_same)
    s_opp = _fmt_dec(om_opp)
    if ask_sum:
        kq_str = s_ob
        ask_txt = 'tổng các giá trị độ dài có thể có của đoạn thẳng $O%s$' % pM
        end_txt = 'Vậy tổng các giá trị độ dài có thể có của $O%s$ là: $%s + %s = %s\\text{ (cm)}$.' % (pM, s_same, s_opp, s_ob)
    else:
        kq_str = s_oa
        ask_txt = 'hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất có thể có của độ dài đoạn thẳng $O%s$' % pM
        end_txt = 'Vậy hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất của $O%s$ là: $%s - %s = %s\\text{ (cm)}$.' % (pM, s_same, s_opp, s_oa)
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy điểm $O$. Lấy hai điểm $%s$ và $%s$ thuộc đường thẳng $xy$ sao cho $O%s = %s\\text{ cm}$ và $O%s = %s\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Tính %s (đơn vị: $\\text{cm}$).' % (pA, pB, pA, s_oa, pB, s_ob, pM, pA, pB, ask_txt))
    ab_same = ob - oa
    ab_opp = oa + ob
    mb_opp = ab_opp / Decimal('2')
    loigiai = ('Xét hai trường hợp vị trí của $%s$ và $%s$ trên đường thẳng $xy$:\\\n- Trường hợp 1 ($%s, %s$ nằm cùng phía đối với $O$): Vì $O%s < O%s$ nên $%s$ nằm giữa $O, %s$, suy ra $%s%s = %s - %s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$ và $O%s = %s + %s = %s\\text{ cm}$.\\\n- Trường hợp 2 ($%s, %s$ nằm khác phía đối với $O$): $O$ nằm giữa $%s, %s$, suy ra $%s%s = %s + %s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$. Trên tia $O%s$, vì $%s%s < O%s$ nên $O%s = %s - %s = %s\\text{ cm}$.\\\n%s' % (pA, pB, pA, pB, pA, pB, pA, pB, pA, pB, s_ob, s_oa, _fmt_dec(ab_same), pA, pM, _fmt_dec(ab_same / Decimal('2')), pM, s_oa, _fmt_dec(ab_same / Decimal('2')), s_same, pA, pB, pA, pB, pA, pB, s_oa, s_ob, _fmt_dec(ab_opp), pM, pB, _fmt_dec(mb_opp), pB, pM, pB, pB, pM, s_ob, _fmt_dec(mb_opp), s_opp, end_txt))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
