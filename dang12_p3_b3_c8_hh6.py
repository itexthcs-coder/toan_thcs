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
def bt_dang12_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    oa = random.choice([2, 3, 4, 5])
    ob = oa + random.choice([3, 4, 5])
    oc = random.choice([2, 3, 4, 5])
    od = oc + random.choice([3, 4, 6])
    ab = ob - oa
    cd = od - oc
    ac = oa + oc
    bd = ob + od
    ans = (ac + bd) - (ab + cd)
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy điểm $O$. Trên tia $Ox$ lấy hai điểm $%s, %s$ sao cho $O%s = %d\\text{ cm}$, $O%s = %d\\text{ cm}$. '
        'Trên tia đối $Oy$ lấy hai điểm $%s, %s$ sao cho $O%s = %d\\text{ cm}$, $O%s = %d\\text{ cm}$. '
        'Tính giá trị biểu thức $(%s%s + %s%s) - (%s%s + %s%s)$ (đơn vị: $\\text{cm}$).'
    ) % (pA, pB, pA, oa, pB, ob, pC, pD, pC, oc, pD, od, pA, pC, pB, pD, pA, pB, pC, pD)
    loigiai = (
        '- Trên tia $Ox$ có $O%s < O%s$ ($%d < %d$) nên $%s$ nằm giữa $O$ và $%s$, suy ra $%s%s = %d - %d = %d\\text{ cm}$.\\\\\n'
        '- Trên tia $Oy$ có $O%s < O%s$ ($%d < %d$) nên $%s$ nằm giữa $O$ và $%s$, suy ra $%s%s = %d - %d = %d\\text{ cm}$.\\\\\n'
        '- Vì $O$ nằm giữa các cặp điểm thuộc hai tia đối nhau $Ox, Oy$ nên $%s%s = %d + %d = %d\\text{ cm}$ và $%s%s = %d + %d = %d\\text{ cm}$.\\\\\n'
        'Vậy $(%s%s + %s%s) - (%s%s + %s%s) = (%d + %d) - (%d + %d) = %d - %d = %d\\text{ (cm)}$.'
    ) % (pA, pB, oa, ob, pA, pB, pA, pB, ob, oa, ab, pC, pD, oc, od, pC, pD, pC, pD, od, oc, cd, pA, pC, oa, oc, ac, pB, pD, ob, od, bd, pA, pC, pB, pD, pA, pB, pC, pD, ac, bd, ab, cd, ac + bd, ab + cd, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
