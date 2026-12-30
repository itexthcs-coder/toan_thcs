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


def bt_dang14_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E'], 5)
    pA, pB, pC, pD, pE = pts
    a_10 = random.choice([20, 30, 40, 50, 60, 70, 80, 90])
    a = Decimal(str(a_10)) / Decimal('10')
    ac = 2 * a
    ad = 4 * a
    ae = 8 * a
    be = 7 * a
    s_a = _fmt_dec(a)
    s_ac = _fmt_dec(ac)
    s_ad = _fmt_dec(ad)
    s_ae = _fmt_dec(ae)
    s_be = _fmt_dec(be)
    kq_str = s_be
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %s\\text{ cm}$. Trên tia $%s%s$ lần lượt lấy các điểm $%s, %s, %s$ sao cho $%s$ là trung điểm của đoạn thẳng $%s%s$, $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s$ là trung điểm của đoạn thẳng $%s%s$. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu xăng-ti-mét?' % (pA, pB, s_a, pA, pB, pC, pD, pE, pB, pA, pC, pC, pA, pD, pD, pA, pE, pB, pE))
    loigiai = ('Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\nTrên tia $%s%s$, vì $%s%s < %s%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pB, pA, pC, pA, pC, pA, pB, s_a, s_ac, pC, pA, pD, pA, pD, pA, pC, s_ac, s_ad, pD, pA, pE, pA, pE, pA, pD, s_ad, s_ae, pA, pE, pA, pB, pA, pE, pB, pA, pE, pB, pE, pA, pE, pA, pB, s_ae, s_a, s_be))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
