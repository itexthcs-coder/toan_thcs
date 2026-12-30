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


def bt_dang10_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N'], 6)
    pA, pB, pC, pD, pM, pN = pts
    ab_dm_10 = random.choice([12, 15, 16, 18, 22, 24])
    ab_dm = Decimal(str(ab_dm_10)) / Decimal('10')
    ab_cm = Decimal(str(ab_dm_10))
    am_cm = ab_cm / Decimal('2')
    cd_mm = random.choice([40, 50, 60, 70, 80, 90])
    cd_cm = Decimal(str(cd_mm)) / Decimal('10')
    cn_cm = cd_cm / Decimal('2')
    diff_cm = am_cm - cn_cm
    kq_str = _fmt_dec(diff_cm)
    noidungcauhoi = ('Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$ có độ dài $%s\\text{ dm}$ và $%s$ là trung điểm của đoạn thẳng $%s%s$ có độ dài $%d\\text{ mm}$. Hiệu độ dài $%s%s - %s%s$ bằng bao nhiêu xăng-ti-mét?' % (pM, pA, pB, _fmt_dec(ab_dm), pN, pC, pD, cd_mm, pA, pM, pC, pN))
    loigiai = ('Đổi đơn vị: $%s%s = %s\\text{ dm} = %s\\text{ cm}$ và $%s%s = %d\\text{ mm} = %s\\text{ cm}$.\\\nVì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\nVì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%s}{2} = %s\\text{ (cm)}$.\\\nVậy $%s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pA, pB, _fmt_dec(ab_dm), _fmt_dec(ab_cm), pC, pD, cd_mm, _fmt_dec(cd_cm), pM, pA, pB, pA, pM, _fmt_dec(ab_cm), _fmt_dec(am_cm), pN, pC, pD, pC, pN, _fmt_dec(cd_cm), _fmt_dec(cn_cm), pA, pM, pC, pN, _fmt_dec(am_cm), _fmt_dec(cn_cm), kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
