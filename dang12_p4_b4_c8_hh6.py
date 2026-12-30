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


def bt_dang12_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'F', 'M', 'N', 'P'], 9)
    pA, pB, pC, pD, pE, pF, pM, pN, pP = pts
    ab_dm_10 = random.choice([12, 14, 16, 18])
    ab_dm = Decimal(str(ab_dm_10)) / Decimal('10')
    ab_cm = ab_dm_10
    am_cm = Decimal(str(ab_cm)) / Decimal('2')
    cd_cm = random.choice([15, 17, 19])
    cn_cm = Decimal(str(cd_cm)) / Decimal('2')
    ef_mm = random.choice([100, 110, 130])
    ef_cm = Decimal(str(ef_mm)) / Decimal('10')
    ep_cm = ef_cm / Decimal('2')
    total_cm = am_cm + cn_cm + ep_cm
    items_cmp = [(ep_cm, '%s%s' % (pE, pP)), (am_cm, '%s%s' % (pA, pM)), (cn_cm, '%s%s' % (pC, pN))]
    items_cmp.sort(key=lambda t: t[0])
    order_str = '$%s < %s < %s$' % (items_cmp[0][1], items_cmp[1][1], items_cmp[2][1])
    if items_cmp[0][0] == items_cmp[1][0]:
        order_str = '$%s = %s < %s$' % (items_cmp[0][1], items_cmp[1][1], items_cmp[2][1])
    elif items_cmp[1][0] == items_cmp[2][0]:
        order_str = '$%s < %s = %s$' % (items_cmp[0][1], items_cmp[1][1], items_cmp[2][1])
    noidungcauhoi = (
        'Cho ba đoạn thẳng $%s%s = %s\\text{ dm}$, $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ mm}$. Gọi $%s, %s, %s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài các đoạn thẳng $%s%s$, $%s%s$ và $%s%s$ theo đơn vị xăng-ti-mét.\n'
        '\\item Sắp xếp các đoạn thẳng $%s%s, %s%s, %s%s$ theo thứ tự độ dài tăng dần và tính tổng độ dài ba đoạn thẳng đó.\n'
        '\\end{enumEX}'
    ) % (pA, pB, _fmt_dec(ab_dm), pC, pD, cd_cm, pE, pF, ef_mm, pM, pN, pP, pA, pB, pC, pD, pE, pF, pA, pM, pC, pN, pE, pP, pA, pM, pC, pN, pE, pP)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đổi đơn vị: $%s%s = %s\\text{ dm} = %d\\text{ cm}$; $%s%s = %d\\text{ mm} = %s\\text{ cm}$.\\\n'
        'Vì $%s, %s, %s$ lần lượt là trung điểm của $%s%s, %s%s, %s%s$ nên:\\\n'
        '$%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$; $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$; $%s%s = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\n'
        '\\item Thứ tự tăng dần của độ dài ba đoạn thẳng là: %s.\\\n'
        'Tổng độ dài ba đoạn thẳng đó là: $%s + %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, _fmt_dec(ab_dm), ab_cm, pE, pF, ef_mm, _fmt_dec(ef_cm), pM, pN, pP, pA, pB, pC, pD, pE, pF, pA, pM, ab_cm, _fmt_dec(am_cm), pC, pN, cd_cm, _fmt_dec(cn_cm), pE, pP, _fmt_dec(ef_cm), _fmt_dec(ep_cm), order_str, _fmt_dec(am_cm), _fmt_dec(cn_cm), _fmt_dec(ep_cm), _fmt_dec(total_cm))
    return _p4_wrap(noidungcauhoi, loigiai)
