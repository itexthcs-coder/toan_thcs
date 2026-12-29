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

def bt_dang2_p1_b1_c8_hh6(self):
    p1, p2 = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 2)
    d = random.choice(['a', 'b', 'd', 'm', 'n', 'p'])
    mode = random.choice(['to_symbol', 'to_text'])
    if mode == 'to_symbol':
        phrase_in = random.choice(['thuộc đường thẳng', 'nằm trên đường thẳng'])
        phrase_out = random.choice(['không thuộc đường thẳng', 'không nằm trên đường thẳng'])
        noidungcauhoi = ('Cho điểm $%s$ %s $%s$ và điểm $%s$ %s $%s$. Cách viết kí hiệu đúng là' % (p1, phrase_in, d, p2, phrase_out, d))
        da = '$%s \\in %s$ và $%s \\notin %s$' % (p1, d, p2, d)
        ds = [
            '$%s \\notin %s$ và $%s \\in %s$' % (p1, d, p2, d),
            '$%s \\in %s$ và $%s \\in %s$' % (p1, d, p2, d),
            '$%s \\notin %s$ và $%s \\notin %s$' % (p1, d, p2, d),
        ]
        loigiai = ('Điểm $%s$ %s $%s$ được kí hiệu là $%s \\in %s$.\\\\\nĐiểm $%s$ %s $%s$ được kí hiệu là $%s \\notin %s$.' % (p1, phrase_in, d, p1, d, p2, phrase_out, d, p2, d))
    else:
        noidungcauhoi = ('Kí hiệu $%s \\notin %s$ và $%s \\in %s$ có nghĩa là' % (p1, d, p2, d))
        da = 'Điểm $%s$ không thuộc đường thẳng $%s$ và điểm $%s$ thuộc đường thẳng $%s$' % (p1, d, p2, d)
        ds = [
            'Điểm $%s$ thuộc đường thẳng $%s$ và điểm $%s$ không thuộc đường thẳng $%s$' % (p1, d, p2, d),
            'Cả hai điểm $%s$ và $%s$ đều thuộc đường thẳng $%s$' % (p1, p2, d),
            'Cả hai điểm $%s$ và $%s$ đều không thuộc đường thẳng $%s$' % (p1, p2, d),
        ]
        loigiai = ('Kí hiệu $\\notin$ đọc là "không thuộc" và kí hiệu $\\in$ đọc là "thuộc". Do đó $%s \\notin %s$ và $%s \\in %s$ nghĩa là điểm $%s$ không thuộc đường thẳng $%s$ và điểm $%s$ thuộc đường thẳng $%s$.' % (p1, d, p2, d, p1, d, p2, d))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
