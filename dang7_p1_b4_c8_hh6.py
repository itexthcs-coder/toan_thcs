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
def bt_dang7_p1_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q', 'N'], 3)
    pA, pB, pM = pts
    noidungcauhoi = ('Cho $%s$ là trung điểm của đoạn thẳng $%s%s$. Khẳng định nào sau đây \\textbf{sai}?' % (pM, pA, pB))
    da = 'Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pM, pB, pM)
    ds = [
        'Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pM, pA, pM, pB),
        'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pA, pM, pB),
        'Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA, pM, pA, pB),
    ]
    loigiai = ('Vì $%s$ là trung điểm của $%s%s$ nên $%s$ nằm giữa $%s$ và $%s$. Do đó $%s%s$ và $%s%s$ là hai tia đối nhau, $%s%s$ trùng với $%s%s$, còn $%s$ và $%s$ cùng phía đối với $%s$. Hai tia $%s%s$ và $%s%s$ khác gốc ($%s \\ne %s$) nên không phải hai tia đối nhau.' % (pM, pA, pB, pM, pA, pB, pM, pA, pM, pB, pA, pM, pA, pB, pA, pM, pB, pA, pM, pB, pM, pA, pB))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
