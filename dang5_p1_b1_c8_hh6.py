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

def bt_dang5_p1_b1_c8_hh6(self):
    p1, p2, p3 = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 3)
    mode = random.choice(['collinear', 'non_collinear'])
    if mode == 'collinear':
        noidungcauhoi = ('Ba điểm $%s, %s, %s$ được gọi là thẳng hàng khi nào?' % (p1, p2, p3))
        da = 'Cả ba điểm $%s, %s, %s$ cùng thuộc một đường thẳng' % (p1, p2, p3)
        ds = [
            'Chỉ có hai điểm $%s$ và $%s$ cùng thuộc một đường thẳng' % (p1, p2),
            'Không có đường thẳng nào cùng đi qua cả ba điểm $%s, %s, %s$' % (p1, p2, p3),
            'Có đúng ba đường thẳng phân biệt đi qua từng cặp điểm $%s, %s, %s$' % (p1, p2, p3),
        ]
        loigiai = ('Theo định nghĩa: Ba điểm thẳng hàng là ba điểm cùng thuộc một đường thẳng. Vậy ba điểm $%s, %s, %s$ thẳng hàng khi cả ba điểm cùng thuộc một đường thẳng.' % (p1, p2, p3))
    else:
        noidungcauhoi = ('Ba điểm $%s, %s, %s$ được gọi là không thẳng hàng khi nào?' % (p1, p2, p3))
        da = 'Không có đường thẳng nào cùng đi qua cả ba điểm $%s, %s, %s$' % (p1, p2, p3)
        ds = [
            'Cả ba điểm $%s, %s, %s$ cùng nằm trên một đường thẳng' % (p1, p2, p3),
            'Hai điểm $%s$ và $%s$ không có đường thẳng nào đi qua' % (p1, p2),
            'Đường thẳng $%s%s$ đi qua điểm $%s$' % (p1, p2, p3),
        ]
        loigiai = ('Ba điểm không thẳng hàng là ba điểm không cùng thuộc bất kì đường thẳng nào, tức là không có đường thẳng nào cùng đi qua cả ba điểm $%s, %s, %s$.' % (p1, p2, p3))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
