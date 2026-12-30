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
def bt_dang18_p2_b3_c8_hh6(self):
    step_cm = random.choice([50, 55, 60])
    step_m = Decimal(str(step_cm)) / Decimal('100')
    n1 = random.choice([7, 8, 9])
    n2 = random.choice([10, 11, 12])
    d1_m = Decimal(str(n1)) * step_m
    d2_m = Decimal(str(n2)) * step_m
    tot_m = d1_m + d2_m
    tot_cm = int((tot_m * Decimal('100')).to_integral_value())
    noidungcauhoi = ('Để ước lượng chiều dài lớp học theo đường thẳng từ mép tường đầu lớp $A$ đến mép tường cuối lớp $B$, bạn Nam bước thẳng từ $A$ đến vị trí bục giữa lớp $M$ hết đúng $%d$ bước chân, rồi từ $M$ bước tiếp đến $B$ hết đúng $%d$ bước chân. Biết mỗi bước chân của Nam dài trung bình $%s\\text{ m}$ (coi $A, M, B$ thẳng hàng).' % (n1, n2, _fmt_dec(step_m)))
    pair1 = (
        ('\\True Quãng đường từ mép tường đầu lớp $A$ đến vị trí $M$ dài khoảng $%s\\text{ m}$' % _fmt_dec(d1_m),
         'Đúng. Độ dài đoạn $AM$ khoảng: $%d \\cdot %s = %s\\text{ (m)}$.' % (n1, _fmt_dec(step_m), _fmt_dec(d1_m))),
        ('Quãng đường từ mép tường đầu lớp $A$ đến vị trí $M$ dài khoảng $%s\\text{ m}$' % _fmt_dec(d1_m + Decimal('1')),
         'Sai. Độ dài đoạn $AM$ khoảng $%d \\cdot %s = %s\\text{ (m)}$.' % (n1, _fmt_dec(step_m), _fmt_dec(d1_m))),
    )
    pair2 = (
        ('\\True Quãng đường từ vị trí $M$ đến mép tường cuối lớp $B$ dài hơn quãng đường $AM$ khoảng $%s\\text{ m}$' % _fmt_dec(d2_m - d1_m),
         'Đúng. $MB \\approx %d \\cdot %s = %s\\text{ m}$, nên $MB - AM \\approx %s - %s = %s\\text{ (m)}$ (hoặc $(%d - %d) \\cdot %s = %s\\text{ m}$).' % (n2, _fmt_dec(step_m), _fmt_dec(d2_m), _fmt_dec(d2_m), _fmt_dec(d1_m), _fmt_dec(d2_m - d1_m), n2, n1, _fmt_dec(step_m), _fmt_dec(d2_m - d1_m))),
        ('Đoạn thẳng $MB$ ngắn hơn đoạn thẳng $AM$' % (),
         'Sai. Vì từ $M$ đến $B$ đi hết $%d$ bước nhiều hơn $%d$ bước nên $MB > AM$.' % (n2, n1)),
    )
    pair3 = (
        ('\\True Chiều dài lớp học $AB$ khoảng $%s\\text{ m}$' % _fmt_dec(tot_m),
         'Đúng. Vì $M$ nằm giữa $A$ và $B$ nên $AB = AM + MB \\approx %s + %s = %s\\text{ (m)}$ (tổng cộng $%d + %d = %d$ bước chân).' % (_fmt_dec(d1_m), _fmt_dec(d2_m), _fmt_dec(tot_m), n1, n2, n1 + n2)),
        ('Chiều dài lớp học $AB$ khoảng $%d\\text{ cm}$' % (tot_cm // 10),
         'Sai. $%s\\text{ m} = %s \\cdot 100 = %d\\text{ cm}$, không phải $%d\\text{ cm}$.' % (_fmt_dec(tot_m), _fmt_dec(tot_m), tot_cm, tot_cm // 10)),
    )
    pair4 = (
        ('\\True Đổi sang đơn vị xăng-ti-mét, chiều dài lớp học khoảng $%d\\text{ cm}$' % tot_cm,
         'Đúng. Ta có $%s\\text{ m} = %d\\text{ cm}$.' % (_fmt_dec(tot_m), tot_cm)),
        ('Tổng số bước chân bạn Nam đã bước từ $A$ đến $B$ là $%d$ bước' % (n1 + n2 + 2),
         'Sai. Tổng số bước chân là $%d + %d = %d$ (bước).' % (n1, n2, n1 + n2)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
