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


def bt_dang15_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pC, pN, pM, pB = pts
    ac = random.choice([5, 6, 7, 8, 9, 10, 11, 13, 15])
    cb = random.choice([4, 6, 8, 10])
    ab = ac + cb
    mb = Decimal(str(ab)) / Decimal('2')
    nb = Decimal(str(cb)) / Decimal('2')
    mn = mb - nb
    kq_str = _fmt_dec(mn)
    noidungcauhoi = ('Cho đoạn thẳng $%s%s$, điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ sao cho $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Gọi $%s$ và $%s$ lần lượt là trung điểm của hai đoạn thẳng $%s%s$ và $%s%s$. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu xăng-ti-mét?' % (pA, pB, pC, pA, pB, pA, pC, ac, pC, pB, cb, pM, pN, pA, pB, pC, pB, pM, pN))
    loigiai = ('Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\\\nVì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\nVì $%s$ là trung điểm $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\nTrên tia $%s%s$, vì $%s%s < %s%s$ ($%s < %s$) nên $%s$ nằm giữa $%s$ và $%s$.\\\nVậy $%s%s = %s%s - %s%s = %s - %s = %s\\text{ (cm)}$.' % (pC, pA, pB, pA, pB, pA, pC, pC, pB, ac, cb, ab, pM, pA, pB, pM, pB, ab, _fmt_dec(mb), pN, pC, pB, pN, pB, cb, _fmt_dec(nb), pB, pA, pB, pN, pB, pM, _fmt_dec(nb), _fmt_dec(mb), pN, pB, pM, pM, pN, pM, pB, pN, pB, _fmt_dec(mb), _fmt_dec(nb), kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
