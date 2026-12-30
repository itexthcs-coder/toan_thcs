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


def bt_dang6_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 3)
    pA, pB, pM = pts
    oa_10 = random.choice([15, 20, 25, 30])
    am_10 = random.choice([10, 15, 20, 25])
    oa = Decimal(str(oa_10)) / Decimal('10')
    am = Decimal(str(am_10)) / Decimal('10')
    om = oa + am
    ob = oa + 2 * am
    s_oa = _fmt_dec(oa)
    s_om = _fmt_dec(om)
    s_am = _fmt_dec(am)
    s_ab = _fmt_dec(2 * am)
    s_ob = _fmt_dec(ob)
    kq_str = s_ob
    noidungcauhoi = ('Trên tia $Ox$ lấy hai điểm $%s$ và $%s$ sao cho $O%s = %s\\text{ cm}$ và $O%s < O%s$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Biết độ dài $O%s = %s\\text{ cm}$, độ dài đoạn thẳng $O%s$ bằng bao nhiêu xăng-ti-mét?' % (pA, pB, pA, s_oa, pA, pB, pM, pA, pB, pM, s_om, pB))
    loigiai = ('Trên tia $Ox$, vì $%s$ nằm giữa $O$ và $%s$ còn $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm giữa $O$ và $%s$.\\\nSuy ra $%s%s = O%s - O%s = %s - %s = %s\\text{ (cm)}$.\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %s\\text{ (cm)}$.\\\nVậy $O%s = O%s + %s%s = %s + %s = %s\\text{ (cm)}$.' % (pA, pB, pM, pA, pB, pA, pM, pA, pM, pM, pA, s_om, s_oa, s_am, pM, pA, pB, pA, pB, pA, pM, s_am, s_ab, pB, pA, pA, pB, s_oa, s_ab, s_ob))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
