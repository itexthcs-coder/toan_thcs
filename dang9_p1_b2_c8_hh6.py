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

def bt_dang9_p1_b2_c8_hh6(self):
    pO = random.choice(['O', 'I', 'M', 'A'])
    pair = random.choice([('x', 'y'), ('u', 'v'), ('a', 'b'), ('m', 'n')])
    lx, ly = pair
    pK = random.choice(['K', 'P', 'Q', 'B'])
    while pK == pO:
        pK = 'B'
    mode = random.choice(['on_line', 'on_ray'])
    if mode == 'on_line':
        noidungcauhoi = ('Cho đường thẳng $%s%s$ và một điểm $%s$ nằm trên đường thẳng $%s%s$. Điểm $%s$ chia đường thẳng $%s%s$ thành mấy tia gốc $%s$?' % (lx, ly, pO, lx, ly, pO, lx, ly, pO))
        da = '$2$ tia (tia $%s%s$ và tia $%s%s$)' % (pO, lx, pO, ly)
        ds = [
            '$1$ tia duy nhất',
            '$3$ tia',
            '$4$ tia',
        ]
        loigiai = ('Một điểm $%s$ nằm trên đường thẳng $%s%s$ chia đường thẳng đó thành hai phần, tạo thành đúng $2$ tia đối nhau gốc $%s$ là tia $%s%s$ và tia $%s%s$.' % (pO, lx, ly, pO, pO, lx, pO, ly))
    else:
        noidungcauhoi = ('Cho tia $%s%s$ và lấy điểm $%s$ thuộc tia $%s%s$ ($%s \\ne %s$). Số tia phân biệt gốc $%s$ có trong hình là' % (pO, lx, pK, pO, lx, pK, pO, pO))
        da = '$1$ tia (vì tia $%s%s$ trùng với tia $%s%s$)' % (pO, pK, pO, lx)
        ds = [
            '$2$ tia (tia $%s%s$ và tia $%s%s$)' % (pO, pK, pO, lx),
            '$3$ tia',
            '$0$ tia',
        ]
        loigiai = ('Vì điểm $%s$ thuộc tia $%s%s$ ($%s \\ne %s$) nên tia $%s%s$ chính là tia $%s%s$ (chúng trùng nhau). Do đó chỉ có $1$ tia gốc $%s$ duy nhất.' % (pK, pO, lx, pK, pO, pO, pK, pO, lx, pO))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
