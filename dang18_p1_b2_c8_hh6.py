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

def bt_dang18_p1_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    lx = random.choice(['x', 'm', 't', 'y'])
    noidungcauhoi = ('Cho điểm $%s$ nằm trên tia $%s%s$, điểm $%s$ nằm trên tia $%s%s$ (biết ba điểm $%s, %s, %s$ phân biệt). Khẳng định nào sau đây \\textbf{đúng}?' % (pC, pA, lx, pB, pC, lx, pA, pB, pC))
    da = 'Điểm $%s$ vừa nằm trên tia $%s%s$ vừa nằm trên tia $%s%s$' % (pC, pA, pB, pB, pA)
    ds = [
        'Điểm $%s$ nằm trên tia $%s%s$' % (pA, pB, pC),
        'Tia $%s%s$ và tia $%s%s$ là hai tia đối nhau' % (pC, pB, pB, pC),
        'Tia $%s%s$ và tia $%s%s$ là hai tia đối nhau' % (pC, pA, pC, lx),
    ]
    # Wait: tia CA and tia Cx ARE opposite rays!! Fix that distractor!
    ds = [
        'Điểm $%s$ nằm trên tia $%s%s$' % (pA, pB, pC),
        'Tia $%s%s$ và tia $%s%s$ là hai tia đối nhau' % (pC, pB, pB, pC),
        'Tia $%s%s$ và tia $%s%s$ là hai tia trùng nhau' % (pC, pA, pC, lx),
    ]
    loigiai = ('Vì $%s$ thuộc tia $%s%s$ và $%s$ thuộc tia $%s%s$ ($%s, %s, %s$ phân biệt) nên thứ tự các điểm trên tia $%s%s$ là $%s - %s - %s$. Do đó điểm $%s$ nằm giữa $%s$ và $%s$, suy ra điểm $%s$ vừa thuộc tia $%s%s$ vừa thuộc tia $%s%s$. (Ngoài ra tia $%s%s$ và tia $%s%s$ đối nhau chứ không trùng nhau; $%s%s$ và $%s%s$ khác gốc nên không đối nhau).' % (pC, pA, lx, pB, pC, lx, pA, pB, pC, pA, lx, pA, pC, pB, pC, pA, pB, pC, pA, pB, pB, pA, pC, pA, pC, lx, pC, pB, pB, pC))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
