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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang8_p1_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q'], 3)
    pA, pB, pM = pts
    is_mid = random.choice([True, False])
    a = random.choice([4, 5, 6, 7])
    if is_mid:
        ab = 2 * a
        noidungcauhoi = ('Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Biết $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Khẳng định nào sau đây đúng?' % (pM, pA, pB, pA, pB, ab, pA, pM, a))
        da = '$%s%s = %d\\text{ cm}$ và $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, a, pM, pA, pB)
        ds = [
            '$%s%s = %d\\text{ cm}$ và $%s$ không là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, a, pM, pA, pB),
            '$%s%s = %d\\text{ cm}$ và $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, ab + a, pM, pA, pB),
            'Không đủ dữ kiện để xác định $%s$ có phải trung điểm của $%s%s$ hay không' % (pM, pA, pB),
        ]
        loigiai = ('Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ cm}$. Vì $%s$ nằm giữa $%s, %s$ và $%s%s = %s%s = %d\\text{ cm}$ nên $%s$ là trung điểm của $%s%s$.' % (pM, pA, pB, pM, pB, pA, pB, pA, pM, ab, a, a, pM, pA, pB, pM, pA, pM, pB, a, pM, pA, pB))
    else:
        mb = a + random.choice([2, 3])
        ab = a + mb
        noidungcauhoi = ('Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Biết $%s%s = %d\\text{ cm}$ và $%s%s = %d\\text{ cm}$. Khẳng định nào sau đây đúng?' % (pM, pA, pB, pA, pB, ab, pA, pM, a))
        da = '$%s%s = %d\\text{ cm}$ và $%s$ không là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, mb, pM, pA, pB)
        ds = [
            '$%s%s = %d\\text{ cm}$ và $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, mb, pM, pA, pB),
            '$%s%s = %d\\text{ cm}$ và $%s$ là trung điểm của đoạn thẳng $%s%s$' % (pM, pB, a, pM, pA, pB),
            '$%s$ không thuộc đoạn thẳng $%s%s$' % (pM, pA, pB),
        ]
        loigiai = ('Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s = %s%s - %s%s = %d - %d = %d\\text{ cm}$. Vì $%s%s \\ne %s%s$ ($%d \\ne %d$) nên $%s$ không phải là trung điểm của đoạn thẳng $%s%s$.' % (pM, pA, pB, pM, pB, pA, pB, pA, pM, ab, a, mb, pM, pA, pM, pB, a, mb, pM, pA, pB))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
