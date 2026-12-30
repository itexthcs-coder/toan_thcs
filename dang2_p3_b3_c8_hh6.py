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
def bt_dang2_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    ab_10 = random.choice([12, 15, 18, 22, 24])
    bc_10 = random.choice([15, 22, 25, 34, 38])
    cd_10 = random.choice([14, 16, 21, 25])
    ac_10 = ab_10 + bc_10
    bd_10 = bc_10 + cd_10
    ad_10 = ab_10 + bc_10 + cd_10
    ac_d = Decimal(str(ac_10)) / Decimal('10')
    bd_d = Decimal(str(bd_10)) / Decimal('10')
    ad_d = Decimal(str(ad_10)) / Decimal('10')
    cd_d = Decimal(str(cd_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    kq_str = _fmt_dec(bc_d)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy bốn điểm $%s, %s, %s, %s$ xếp theo thứ tự đó. '
        'Biết $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$. '
        'Tính độ dài đoạn thẳng $%s%s$ (đơn vị: $\\text{cm}$).'
    ) % (pA, pB, pC, pD, pA, pC, _fmt_dec(ac_d), pB, pD, _fmt_dec(bd_d), pA, pD, _fmt_dec(ad_d), pB, pC)
    loigiai = (
        'Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Vì điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.'
    ) % (pC, pA, pD, pC, pD, pA, pD, pA, pC, _fmt_dec(ad_d), _fmt_dec(ac_d), _fmt_dec(cd_d), pC, pB, pD, pB, pC, pB, pD, pC, pD, _fmt_dec(bd_d), _fmt_dec(cd_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
