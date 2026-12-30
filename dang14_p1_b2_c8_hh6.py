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

def bt_dang14_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 4)
    pA, pB, pC, pD = pts
    mode = random.choice(['lt1', 'chain4'])
    if mode == 'lt1':
        noidungcauhoi = ('Cho bốn điểm thẳng hàng $%s, %s, %s, %s$ sao cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, còn hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$. Khẳng định nào sau đây \\textbf{đúng}?' % (pA, pB, pC, pD, pC, pA, pB, pC, pD, pB))
        da = 'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pA, pB, pD)
        ds = [
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (pA, pB, pD),
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pC, pB, pD),
            'Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pD, pA, pB),
        ]
        loigiai = ('Vì $%s$ nằm giữa $%s$ và $%s$, còn $%s$ và $%s$ nằm khác phía đối với $%s$ nên thứ tự bốn điểm trên đường thẳng là $%s - %s - %s - %s$. Do đó cả hai điểm $%s$ và $%s$ đều nằm về cùng một phía đối với điểm $%s$.' % (pC, pA, pB, pC, pD, pB, pA, pC, pB, pD, pA, pB, pD))
    else:
        noidungcauhoi = ('Cho bốn điểm thẳng hàng $%s, %s, %s, %s$ sao cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, đồng thời điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Khẳng định nào sau đây \\textbf{sai}?' % (pA, pB, pC, pD, pB, pA, pC, pC, pB, pD))
        da = 'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pA, pD, pB)
        ds = [
            'Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pA, pB, pD),
            'Cả hai điểm $%s$ và $%s$ đều nằm giữa hai điểm $%s$ và $%s$' % (pB, pC, pA, pD),
            'Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (pA, pD, pC),
        ]
        loigiai = ('Thứ tự bốn điểm trên đường thẳng là $%s - %s - %s - %s$. Do đó $%s$ nằm giữa $%s$ và $%s$, tức là hai điểm $%s$ và $%s$ nằm khác phía (không cùng phía) đối với điểm $%s$.' % (pA, pB, pC, pD, pB, pA, pD, pA, pD, pB))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
