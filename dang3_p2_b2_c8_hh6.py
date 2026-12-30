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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang3_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 4)
    pA, pB, pM, pN = pts
    noidungcauhoi = ('Cho hai điểm phân biệt $%s$ và $%s$. Gọi $%s$ là điểm nằm giữa hai điểm $%s$ và $%s$; gọi $%s$ là điểm nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$).' % (pA, pB, pM, pA, pB, pN, pA, pB, pN, pA))
    pair1 = (
        ('\\True Điểm $%s$ vừa thuộc tia $%s%s$ vừa thuộc tia $%s%s$' % (pM, pA, pB, pB, pA),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm cùng phía với $%s$ đối với $%s$ (suy ra $%s$ thuộc tia $%s%s$), và $%s$ nằm cùng phía với $%s$ đối với $%s$ (suy ra $%s$ thuộc tia $%s%s$).' % (pM, pA, pB, pM, pB, pA, pM, pA, pB, pM, pA, pB, pM, pB, pA)),
        ('Điểm $%s$ chỉ thuộc tia $%s%s$ và không thuộc tia $%s%s$' % (pM, pA, pB, pB, pA),
         'Sai. Mọi điểm nằm giữa $%s$ và $%s$ đều thuộc cả hai tia $%s%s$ và $%s%s$.' % (pA, pB, pA, pB, pB, pA)),
    )
    pair2 = (
        ('\\True Điểm $%s$ thuộc tia $%s%s$ nhưng không thuộc tia $%s%s$' % (pN, pB, pA, pA, pB),
         'Đúng. Vì $%s$ thuộc tia đối của tia $%s%s$ ($%s \\ne %s$) nên $%s$ không thuộc tia $%s%s$, nhưng tia $%s%s$ kéo dài qua $%s$ nên chứa toàn bộ tia đối của tia $%s%s$, suy ra $%s$ thuộc tia $%s%s$.' % (pN, pA, pB, pN, pA, pN, pA, pB, pB, pA, pA, pA, pB, pN, pB, pA)),
        ('Điểm $%s$ không thuộc cả tia $%s%s$ lẫn tia $%s%s$' % (pN, pA, pB, pB, pA),
         'Sai. Điểm $%s$ thuộc tia đối của tia $%s%s$ nên nằm trên đường thẳng $%s%s$ về phía bên kia của $%s$ so với $%s$, do đó $%s$ thuộc tia $%s%s$.' % (pN, pA, pB, pA, pB, pA, pB, pN, pB, pA)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pN, pA, pB),
         'Đúng. Vì $%s$ nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$) nên tia $%s%s$ chính là tia đối của tia $%s%s$.' % (pN, pA, pB, pN, pA, pA, pN, pA, pB)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pA, pN, pB, pA),
         'Sai. Hai tia $%s%s$ và $%s%s$ có gốc khác nhau ($%s \\ne %s$) nên không thể trùng nhau.' % (pA, pN, pB, pA, pA, pB)),
    )
    pair4 = (
        ('\\True Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (pM, pN, pA),
         'Đúng. Vì $%s$ nằm trên tia $%s%s$ và $%s$ nằm trên tia đối của tia $%s%s$ ($%s, %s \\ne %s$) nên điểm $%s$ nằm giữa $%s$ và $%s$.' % (pM, pA, pB, pN, pA, pB, pM, pN, pA, pA, pM, pN)),
        ('Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA, pB, pB, pA),
         'Sai. Tia $%s%s$ có gốc $%s$, tia $%s%s$ có gốc $%s$, khác gốc nên chúng là hai tia khác nhau.' % (pA, pB, pA, pB, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
