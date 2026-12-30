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
def bt_dang3_p4_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    oa_10 = random.choice([15, 22, 25, 32])
    ab_10 = random.choice([25, 30, 35, 42])
    bc_10 = random.choice([18, 24, 32, 36])
    ob_10 = oa_10 + ab_10
    oc_10 = ob_10 + bc_10
    ac_10 = ab_10 + bc_10
    oa_d = Decimal(str(oa_10)) / Decimal('10')
    ob_d = Decimal(str(ob_10)) / Decimal('10')
    oc_d = Decimal(str(oc_10)) / Decimal('10')
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    ac_d = Decimal(str(ac_10)) / Decimal('10')
    noidungcauhoi = (
        'Trên tia $Ox$, lấy ba điểm $%s, %s, %s$ sao cho $O%s = %s\\text{ cm}$, $O%s = %s\\text{ cm}$ và $O%s = %s\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao điểm $%s$ nằm giữa hai điểm $O, %s$ và điểm $%s$ nằm giữa hai điểm $%s, %s$.\n'
        '\\item Trình bày \\textbf{hai cách} tính độ dài đoạn thẳng $%s%s$ (theo đơn vị $\\text{cm}$).\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pA, _fmt_dec(oa_d), pB, _fmt_dec(ob_d), pC, _fmt_dec(oc_d), pA, pB, pB, pA, pC, pA, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên tia $Ox$, vì $O%s < O%s$ ($%s < %s$) nên điểm $%s$ nằm giữa hai điểm $O$ và $%s$.\\\\\n'
        'Mặt khác, trên tia $Ox$ ta có $O%s < O%s < O%s$ ($%s < %s < %s$) nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Hai cách tính độ dài đoạn thẳng $%s%s$:\n'
        '\\begin{itemize}\n'
        '\\item \\textbf{Cách 1:} Trên tia $Ox$, vì $O%s < O%s$ ($%s < %s$) nên điểm $%s$ nằm giữa $O$ và $%s$. Do đó:\\\\\n'
        '$%s%s = O%s - O%s = %s - %s = %s\\text{ (cm)}$.\n'
        '\\item \\textbf{Cách 2:} Vì $%s$ nằm giữa $O, %s$ nên $%s%s = O%s - O%s = %s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Vì $%s$ nằm giữa $O, %s$ nên $%s%s = O%s - O%s = %s - %s = %s\\text{ (cm)}$.\\\\\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %s + %s = %s\\text{ (cm)}$.\n'
        '\\end{itemize}\n'
        'Cả hai cách đều cho kết quả $%s%s = %s\\text{ cm}$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, _fmt_dec(oa_d), _fmt_dec(ob_d), pA, pB, pA, pB, pC, _fmt_dec(oa_d), _fmt_dec(ob_d), _fmt_dec(oc_d), pB, pA, pC, pA, pC, pA, pC, _fmt_dec(oa_d), _fmt_dec(oc_d), pA, pC, pA, pC, pC, pA, _fmt_dec(oc_d), _fmt_dec(oa_d), _fmt_dec(ac_d), pA, pB, pA, pB, pB, pA, _fmt_dec(ob_d), _fmt_dec(oa_d), _fmt_dec(ab_d), pB, pC, pB, pC, pC, pB, _fmt_dec(oc_d), _fmt_dec(ob_d), _fmt_dec(bc_d), pB, pA, pC, pA, pC, pA, pB, pB, pC, _fmt_dec(ab_d), _fmt_dec(bc_d), _fmt_dec(ac_d), pA, pC, _fmt_dec(ac_d))
    return _p4_wrap(noidungcauhoi, loigiai)
