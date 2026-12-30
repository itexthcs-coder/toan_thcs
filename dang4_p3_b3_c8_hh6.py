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
def bt_dang4_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    ab_10 = random.choice([4, 5, 6, 8])
    bc_10 = random.choice([5, 6, 7, 9])
    cd_10 = random.choice([4, 5, 7, 8])
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    cd_d = Decimal(str(cd_10)) / Decimal('10')
    ac_d = ab_d + bc_d
    bd_d = bc_d + cd_d
    ad_d = ab_d + bc_d + cd_d
    tot_d = ab_d + bc_d + cd_d + ac_d + bd_d + ad_d
    kq_str = _fmt_dec(tot_d)
    noidungcauhoi = (
        'Cho bốn điểm $%s, %s, %s, %s$ thẳng hàng theo thứ tự trên đường thẳng $xy$ sao cho $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$. '
        'Tính tổng độ dài của tất cả $6$ đoạn thẳng có hai đầu mút là hai trong bốn điểm đã cho (đơn vị: $\\text{cm}$).'
    ) % (pA, pB, pC, pD, pA, pB, _fmt_dec(ab_d), pB, pC, _fmt_dec(bc_d), pC, pD, _fmt_dec(cd_d))
    loigiai = (
        'Sáu đoạn thẳng có hai đầu mút là hai trong bốn điểm đã cho gồm $%s%s, %s%s, %s%s, %s%s, %s%s, %s%s$.\\\\\n'
        'Ta tính các đoạn còn lại:\\\\\n'
        '- $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\\\\\n'
        '- $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\\\\\n'
        '- $%s%s = %s%s + %s%s + %s%s = %s + %s + %s = %s\\text{ (cm)}$.\\\\\n'
        'Vậy tổng độ dài của cả $6$ đoạn thẳng là:\\\\\n'
        '$%s + %s + %s + %s + %s + %s = %s\\text{ (cm)}$.'
    ) % (pA, pB, pB, pC, pC, pD, pA, pC, pB, pD, pA, pD, pA, pC, pA, pB, pB, pC, _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(ac_d), pB, pD, pB, pC, pC, pD, _fmt_dec(bc_d), _fmt_dec(cd_d), _fmt_dec(bd_d), pA, pD, pA, pB, pB, pC, pC, pD, _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(cd_d), _fmt_dec(ad_d), _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(cd_d), _fmt_dec(ac_d), _fmt_dec(bd_d), _fmt_dec(ad_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
