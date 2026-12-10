# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""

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
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
from functools import wraps

def bt_dang7_p4_b2_c7_ds7(self):
    # Dạng 7: Tìm hai tham số khi biết đa thức bậc ba có hai nghiệm cho trước
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d_const = random.choice([-8, -6, -4, -2, 2, 4, 8])
        a_ans = (d_const - 6) // 2
        b_ans = -d_const - 1 - a_ans

        s_d = '+ %s' % d_const if d_const > 0 else '- %s' % abs(d_const)

        noidungcauhoi = ('''Cho đa thức $H(x) = x^3 + ax^2 + bx %s$ (với $a, b$ là các hằng số).\\*
Tìm $a$ và $b$ biết rằng đa thức $H(x)$ có hai nghiệm là $x = 1$ và $x = 2$.'''
                         % (s_d))

        loigiai = ('''Vì $x = 1$ là nghiệm của đa thức $H(x)$ nên $H(1) = 0$, ta có:\\*
$1^3 + a \\cdot 1^2 + b \\cdot 1 %s = 0 \\Rightarrow a + b = %s$ (1).\\*
Vì $x = 2$ là nghiệm của đa thức $H(x)$ nên $H(2) = 0$, ta có:\\*
$2^3 + a \\cdot 2^2 + b \\cdot 2 %s = 0 \\Rightarrow 4a + 2b = %s \\Rightarrow 2a + b = %s$ (2).\\*
Lấy (2) trừ (1) theo từng vế ta được:\\*
$(2a + b) - (a + b) = (%s) - (%s) \\Rightarrow a = %s$.\\*
Thay $a = %s$ vào (1) ta được:\\*
$%s + b = %s \\Rightarrow b = %s$.\\*
Vậy $a = %s$ và $b = %s$.'''
                   % (s_d, -d_const - 1,
                      s_d, -d_const - 8, (-d_const - 8) // 2,
                      (-d_const - 8) // 2, -d_const - 1, a_ans,
                      a_ans, a_ans, -d_const - 1, b_ans,
                      a_ans, b_ans))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
