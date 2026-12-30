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


def bt_dang3_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pN, pC, pM, pB = pts
    bc = random.choice([3, 5, 7, 9, 11, 13, 15])
    ac = random.choice([4, 6, 8, 10])
    ab = ac + bc
    mn = Decimal(str(bc)) / Decimal('2')
    kq_str = _fmt_dec(mn)
    noidungcauhoi = ('Trên đoạn thẳng $%s%s$ dài $%d\\text{ cm}$, lấy điểm $%s$ sao cho $%s%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$ và $%s$ là trung điểm của đoạn thẳng $%s%s$. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu xăng-ti-mét?' % (pA, pB, ab, pC, pA, pC, ac, pM, pA, pB, pN, pA, pC, pM, pN))
    am = Decimal(str(ab)) / Decimal('2')
    an = Decimal(str(ac)) / Decimal('2')
    loigiai = ('Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\nTrên tia $%s%s$, vì $%s%s < %s%s$ ($%s < %s$) nên điểm $%s$ nằm giữa $%s$ và $%s$.\\\nVậy $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pM, pA, pB, pA, pM, ab, _fmt_dec(am), pN, pA, pC, pA, pN, ac, _fmt_dec(an), pA, pB, pA, pN, pA, pM, _fmt_dec(an), _fmt_dec(am), pN, pA, pM, pM, pN, pA, pM, pA, pN, _fmt_dec(am), _fmt_dec(an), kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
