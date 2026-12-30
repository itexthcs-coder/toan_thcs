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
def bt_dang4_p2_b3_c8_hh6(self):
    # Base in mm: ab = cd < ef < gh
    ab_mm = random.choice([35, 45, 55, 65])
    ef_mm = ab_mm + 15
    gh_mm = ab_mm + 35
    ab_cm = Decimal(str(ab_mm)) / Decimal('10')
    cd_dm = Decimal(str(ab_mm)) / Decimal('100')
    ef_cm = Decimal(str(ef_mm)) / Decimal('10')
    gh_m = Decimal(str(gh_mm)) / Decimal('1000')
    sum_ab_ef = ab_cm + ef_cm
    noidungcauhoi = ('Cho bốn đoạn thẳng có độ dài lần lượt là $AB = %s\\text{ cm}$, $CD = %s\\text{ dm}$, $EF = %d\\text{ mm}$ và $GH = %s\\text{ m}$.' % (_fmt_dec(ab_cm), _fmt_dec(cd_dm), ef_mm, _fmt_dec(gh_m)))
    pair1 = (
        ('\\True Đoạn thẳng $AB$ bằng đoạn thẳng $CD$ (tức là $AB = CD$)' % (),
         'Đúng. Đổi về cùng đơn vị: $AB = %s\\text{ cm} = %d\\text{ mm}$ và $CD = %s\\text{ dm} = %d\\text{ mm}$, nên $AB = CD$.' % (_fmt_dec(ab_cm), ab_mm, _fmt_dec(cd_dm), ab_mm)),
        ('Đoạn thẳng $AB$ dài hơn đoạn thẳng $CD$' % (),
         'Sai. Vì $%s\\text{ dm} = %s\\text{ cm} = AB$ nên hai đoạn thẳng $AB$ và $CD$ có độ dài bằng nhau.' % (_fmt_dec(cd_dm), _fmt_dec(ab_cm))),
    )
    pair2 = (
        ('\\True Đoạn thẳng $GH$ dài nhất trong bốn đoạn thẳng đã cho' % (),
         'Đúng. Ta có $GH = %s\\text{ m} = %d\\text{ mm}$, lớn hơn $EF = %d\\text{ mm}$ và $AB = CD = %d\\text{ mm}$.' % (_fmt_dec(gh_m), gh_mm, ef_mm, ab_mm)),
        ('Đoạn thẳng $EF$ dài hơn đoạn thẳng $GH$' % (),
         'Sai. Đổi $GH = %s\\text{ m} = %d\\text{ mm} > %d\\text{ mm} = EF$, nên $GH$ dài hơn $EF$.' % (_fmt_dec(gh_m), gh_mm, ef_mm)),
    )
    pair3 = (
        ('\\True Thứ tự sắp xếp các đoạn thẳng theo độ dài tăng dần là $AB, CD, EF, GH$ (với $AB = CD$)' % (),
         'Đúng. Đổi về $\\text{mm}$: $AB = CD = %d\\text{ mm} < EF = %d\\text{ mm} < GH = %d\\text{ mm}$.' % (ab_mm, ef_mm, gh_mm)),
        ('Tổng độ dài hai đoạn thẳng $AB$ và $EF$ bằng $%d\\text{ cm}$' % (int(ab_mm // 10) + ef_mm),
         'Sai. Đổi $EF = %d\\text{ mm} = %s\\text{ cm}$, do đó $AB + EF = %s + %s = %s\\text{ (cm)}$.' % (ef_mm, _fmt_dec(ef_cm), _fmt_dec(ab_cm), _fmt_dec(ef_cm), _fmt_dec(sum_ab_ef))),
    )
    pair4 = (
        ('\\True Tổng độ dài hai đoạn thẳng $AB$ và $EF$ bằng $%s\\text{ cm}$' % _fmt_dec(sum_ab_ef),
         'Đúng. Vì $EF = %d\\text{ mm} = %s\\text{ cm}$ nên $AB + EF = %s + %s = %s\\text{ (cm)}$.' % (ef_mm, _fmt_dec(ef_cm), _fmt_dec(ab_cm), _fmt_dec(ef_cm), _fmt_dec(sum_ab_ef))),
        ('Đoạn thẳng $GH$ ngắn hơn đoạn thẳng $CD$ là $%d\\text{ mm}$' % (gh_mm - ab_mm),
         'Sai. Vì $GH = %d\\text{ mm} > %d\\text{ mm} = CD$ nên $GH$ dài hơn $CD$ là $%d\\text{ mm}$.' % (gh_mm, ab_mm, gh_mm - ab_mm)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
