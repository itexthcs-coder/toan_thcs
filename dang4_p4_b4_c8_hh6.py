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


def bt_dang4_p4_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'P', 'Q'], 3)
    pA, pB, pC = pts
    is_mid = random.choice([True, False])
    oa = random.choice([2, 3, 4])
    ab = random.choice([3, 4, 5])
    ob = oa + ab
    if is_mid:
        bc = ab
        oc = ob + bc
        ans_b = 'Vì $%s$ nằm giữa $%s, %s$ và $%s%s = %s%s = %d\\text{ cm}$ nên $%s$ là trung điểm của đoạn thẳng $%s%s$.' % (pB, pA, pC, pA, pB, pB, pC, ab, pB, pA, pC)
    else:
        bc = ab + random.choice([2, 3])
        oc = ob + bc
        ans_b = 'Tuy $%s$ nằm giữa $%s, %s$ nhưng $%s%s = %d\\text{ cm} \\neq %d\\text{ cm} = %s%s$ nên $%s$ không phải là trung điểm của đoạn thẳng $%s%s$.' % (pB, pA, pC, pA, pB, ab, bc, pB, pC, pB, pA, pC)
    noidungcauhoi = (
        'Trên tia $Ox$, lấy ba điểm $%s, %s, %s$ sao cho $O%s = %d\\text{ cm}$, $O%s = %d\\text{ cm}$ và $O%s = %d\\text{ cm}$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong ba điểm $%s, %s, %s$, điểm nào nằm giữa hai điểm còn lại? Tính độ dài các đoạn thẳng $%s%s$ và $%s%s$.\n'
        '\\item Điểm $%s$ có phải là trung điểm của đoạn thẳng $%s%s$ hay không? Vì sao?\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pA, oa, pB, ob, pC, oc, pA, pB, pC, pA, pB, pB, pC, pB, pA, pC)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trên tia $Ox$, ta có $O%s < O%s < O%s$ ($%d < %d < %d$).\\\n'
        'Do đó điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\\\n'
        'Vì $O%s < O%s$ nên $%s$ nằm giữa $O, %s$, suy ra $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.\\\n'
        'Vì $O%s < O%s$ nên $%s$ nằm giữa $O, %s$, suy ra $%s%s = O%s - O%s = %d - %d = %d\\text{ (cm)}$.\n'
        '\\item %s\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, oa, ob, oc, pB, pA, pC, pA, pB, pA, pB, pA, pB, pB, pA, ob, oa, ab, pB, pC, pB, pC, pB, pC, pC, pB, oc, ob, bc, ans_b)
    return _p4_wrap(noidungcauhoi, loigiai)
