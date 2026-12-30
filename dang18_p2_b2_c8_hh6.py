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

def bt_dang18_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N'], 4)
    pA, pB, pC, pD = pts
    noidungcauhoi = ('Một tuyến đường thẳng chạy theo hướng Tây – Đông ($xy$, trong đó $x$ là hướng Tây và $y$ là hướng Đông) đi qua bốn trạm dừng xe buýt phân biệt theo thứ tự từ Tây sang Đông là: $%s, %s, %s, %s$.' % (pA, pB, pC, pD))
    pair1 = (
        ('\\True Xe buýt xuất phát từ trạm $%s$ chạy về hướng Đông sẽ đi theo tia $%s y$ và lần lượt đi qua các trạm $%s, %s$' % (pB, pB, pC, pD),
         'Đúng. Từ trạm $%s$, hướng Đông là tia $%s y$ (chứa các điểm $%s, %s$), nên xe sẽ đi qua trạm $%s$ rồi đến trạm $%s$.' % (pB, pB, pC, pD, pC, pD)),
        ('Từ trạm $%s$, hai tia chỉ hướng đi về phía trạm $%s$ và phía trạm $%s$ trùng nhau' % (pC, pB, pD),
         'Sai. Trạm $%s$ nằm giữa hai trạm $%s$ và $%s$, nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pC, pB, pD, pC, pB, pC, pD)),
    )
    pair2 = (
        ('\\True Hai hướng chạy từ trạm $%s$ về phía Tây (tia $%s x$) và về phía Đông (tia $%s y$) là hai tia đối nhau' % (pB, pB, pB),
         'Đúng. Trạm $%s$ nằm trên đường thẳng $xy$ chia đường thẳng thành hai tia chung gốc $%s$ ngược chiều nhau là tia $%s x$ (tức $%s%s$) và tia $%s y$ (tức $%s%s$).' % (pB, pB, pB, pB, pA, pB, pB, pC)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pA, pB, pD, pC),
         'Sai. Tia $%s%s$ có gốc $%s$ hướng về phía Đông, còn tia $%s%s$ có gốc $%s$ hướng về phía Tây; chúng khác gốc và ngược hướng.' % (pA, pB, pA, pD, pC, pD)),
    )
    pair3 = (
        ('\\True Hai trạm $%s$ và $%s$ nằm cùng phía đối với trạm $%s$' % (pA, pB, pD),
         'Đúng. Theo thứ tự từ Tây sang Đông là $%s - %s - %s - %s$, cả hai trạm $%s$ và $%s$ đều nằm về phía Tây của trạm $%s$, tức là cùng phía đối với $%s$.' % (pA, pB, pC, pD, pA, pB, pD, pD)),
        ('Hai trạm $%s$ và $%s$ nằm cùng phía đối với trạm $%s$' % (pA, pD, pC),
         'Sai. Trạm $%s$ nằm giữa $%s$ và $%s$, nên hai trạm $%s$ và $%s$ nằm khác phía đối với $%s$.' % (pC, pA, pD, pA, pD, pC)),
    )
    pair4 = (
        ('\\True Trạm $%s$ nằm trên cả hai tia $%s%s$ và $%s%s$' % (pB, pA, pD, pD, pA),
         'Đúng. Vì trạm $%s$ nằm giữa hai trạm $%s$ và $%s$, nên $%s$ thuộc cả tia $%s%s$ và tia $%s%s$.' % (pB, pA, pD, pB, pA, pD, pD, pA)),
        ('Trạm $%s$ nằm trên tia $%s%s$' % (pA, pB, pD),
         'Sai. Tia $%s%s$ hướng về phía Đông (chứa $%s, %s$), còn trạm $%s$ nằm ở phía Tây của $%s$ nên không thuộc tia $%s%s$.' % (pB, pD, pC, pD, pA, pB, pB, pD)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
