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

def bt_dang3_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 3)
    p1, p2, p3 = pts[0], pts[1], pts[2]
    mode = random.choice(['from_between', 'to_between'])
    if mode == 'from_between':
        noidungcauhoi = ('Cho ba điểm thẳng hàng $%s, %s, %s$, biết điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Khẳng định nào sau đây đúng?' % (p1, p2, p3, p2, p1, p3))
        da = 'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (p1, p3, p2)
        ds = [
            'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (p1, p3, p2),
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (p1, p2, p3),
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (p2, p3, p1),
        ]
        loigiai = ('Khi điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ trên một đường thẳng thì hai điểm $%s$ và $%s$ nằm ở hai phía khác nhau (khác phía) đối với điểm $%s$.' % (p2, p1, p3, p1, p3, p2))
    else:
        noidungcauhoi = ('Cho ba điểm thẳng hàng $%s, %s, %s$, biết hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$. Khi đó khẳng định nào sau đây đúng?' % (p1, p2, p3, p1, p3, p2))
        da = 'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (p2, p1, p3)
        ds = [
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (p1, p2, p3),
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (p3, p1, p2),
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (p1, p2, p3),
        ]
        loigiai = ('Vì ba điểm $%s, %s, %s$ thẳng hàng và hai điểm $%s, %s$ nằm về hai phía khác nhau đối với điểm $%s$, nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.' % (p1, p2, p3, p1, p3, p2, p2, p1, p3))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
