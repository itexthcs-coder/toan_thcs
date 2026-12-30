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
def bt_dang14_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q'], 4)
    pA, pM, pN, pB = pts
    step_10 = random.choice([12, 14, 15, 18, 25])
    ab_10 = 3 * step_10
    step_d = Decimal(str(step_10)) / Decimal('10')
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    an_d = Decimal('2') * step_d
    tot_all_d = Decimal('10') * step_d
    noidungcauhoi = (
        'Cho đoạn thẳng $%s%s$ dài $%s\\text{ cm}$. Lấy hai điểm $%s, %s$ nằm giữa $%s$ và $%s$ (theo thứ tự $%s, %s, %s, %s$) '
        'sao cho $%s%s = %s%s = %s%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài mỗi đoạn thẳng $%s%s, %s%s, %s%s$ và tính $%s%s, %s%s$.\n'
        '\\item Tính tổng độ dài của tất cả $6$ đoạn thẳng có hai đầu mút là hai trong bốn điểm $%s, %s, %s, %s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, _fmt_dec(ab_d), pM, pN, pA, pB, pA, pM, pN, pB, pA, pM, pM, pN, pN, pB, pA, pM, pM, pN, pN, pB, pA, pN, pM, pB, pA, pM, pN, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì bốn điểm xếp theo thứ tự $%s, %s, %s, %s$ nên $%s%s + %s%s + %s%s = %s%s = %s\\text{ cm}$.\\\\\n'
        'Do ba đoạn bằng nhau nên: $%s%s = %s%s = %s%s = \\dfrac{%s}{3} = %s\\text{ (cm)}$.\\\\\n'
        'Ta có $%s$ nằm giữa $%s, %s$ và $%s$ nằm giữa $%s, %s$, nên $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$ và $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\n'
        '\\item Sáu đoạn thẳng có hai đầu mút là hai trong bốn điểm $%s, %s, %s, %s$ gồm: $%s%s, %s%s, %s%s, %s%s, %s%s, %s%s$.\\\\\n'
        'Tổng độ dài cả $6$ đoạn thẳng là:\\\\\n'
        '$%s + %s + %s + %s + %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (pA, pM, pN, pB, pA, pM, pM, pN, pN, pB, pA, pB, _fmt_dec(ab_d), pA, pM, pM, pN, pN, pB, _fmt_dec(ab_d), _fmt_dec(step_d), pM, pA, pN, pN, pM, pB, pA, pN, pA, pM, pM, pN, _fmt_dec(step_d), _fmt_dec(step_d), _fmt_dec(an_d), pM, pB, pM, pN, pN, pB, _fmt_dec(step_d), _fmt_dec(step_d), _fmt_dec(an_d), pA, pM, pN, pB, pA, pM, pM, pN, pN, pB, pA, pN, pM, pB, pA, pB, _fmt_dec(step_d), _fmt_dec(step_d), _fmt_dec(step_d), _fmt_dec(an_d), _fmt_dec(an_d), _fmt_dec(ab_d), _fmt_dec(tot_all_d))
    return _p4_wrap(noidungcauhoi, loigiai)
