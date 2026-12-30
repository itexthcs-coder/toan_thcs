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
def bt_dang13_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q'], 3)
    pA, pM, pB = pts
    am_10 = random.choice([35, 42, 48, 54, 58, 63])
    mb_10 = random.choice([18, 22, 24, 28, 32])
    ab_dm = Decimal(str(am_10 + mb_10)) / Decimal('100')
    ab_cm = Decimal(str(am_10 + mb_10)) / Decimal('10')
    diff_mm = am_10 - mb_10
    diff_cm = Decimal(str(diff_mm)) / Decimal('10')
    am_cm = Decimal(str(am_10)) / Decimal('10')
    kq_str = _fmt_dec(am_cm)
    noidungcauhoi = (
        'Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ với $%s%s = %s\\text{ dm}$. '
        'Biết đoạn thẳng $%s%s$ dài hơn đoạn thẳng $%s%s$ là $%d\\text{ mm}$. '
        'Tính độ dài đoạn thẳng $%s%s$ theo đơn vị $\\text{cm}$.'
    ) % (pM, pA, pB, pA, pB, _fmt_dec(ab_dm), pA, pM, pM, pB, diff_mm, pA, pM)
    loigiai = (
        'Đổi đơn vị về $\\text{cm}$: $%s%s = %s\\text{ dm} = %s\\text{ cm}$; phần chênh lệch $%d\\text{ mm} = %s\\text{ cm}$.\\\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s + %s%s = %s\\text{ cm}$, đồng thời $%s%s - %s%s = %s\\text{ cm}$.\\\\\n'
        'Vậy độ dài đoạn thẳng $%s%s$ là: $\\dfrac{%s + %s}{2} = %s\\text{ (cm)}$.'
    ) % (pA, pB, _fmt_dec(ab_dm), _fmt_dec(ab_cm), diff_mm, _fmt_dec(diff_cm), pM, pA, pB, pA, pM, pM, pB, _fmt_dec(ab_cm), pA, pM, pM, pB, _fmt_dec(diff_cm), pA, pM, _fmt_dec(ab_cm), _fmt_dec(diff_cm), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
