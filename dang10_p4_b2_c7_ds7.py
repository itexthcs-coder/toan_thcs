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

def bt_dang10_p4_b2_c7_ds7(self):
    # Dạng 10: Chứng minh đa thức luôn nhận các giá trị cố định làm nghiệm độc lập với tham số m
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        p = random.choice([2, 3, 4, 5, 6])
        q = random.choice([2, 3, 4, 5, 7])
        tong_pq = p + q

        noidungcauhoi = ('''Cho đa thức $R(x) = (m - %s)x^3 + %sx^2 - (m + %s)x$ (với $m$ là tham số).\\*
Chứng minh rằng với mọi giá trị của tham số $m$, đa thức $R(x)$ luôn có ít nhất hai nghiệm là $x = 0$ và $x = 1$.'''
                         % (p, tong_pq, q))

        loigiai = ('''- Thay $x = 0$ vào đa thức $R(x)$, ta có:\\*
$R(0) = (m - %s) \\cdot 0^3 + %s \\cdot 0^2 - (m + %s) \\cdot 0 = 0 + 0 - 0 = 0$ với mọi $m$.\\*
Suy ra $x = 0$ luôn là một nghiệm của đa thức $R(x)$.\\*
- Thay $x = 1$ vào đa thức $R(x)$, ta có:\\*
$R(1) = (m - %s) \\cdot 1^3 + %s \\cdot 1^2 - (m + %s) \\cdot 1$\\*
$R(1) = m - %s + %s - m - %s = (m - m) + (-%s + %s - %s) = 0$ với mọi $m$.\\*
Suy ra $x = 1$ cũng luôn là một nghiệm của đa thức $R(x)$.\\*
Vậy với mọi giá trị của tham số $m$, đa thức $R(x)$ luôn có ít nhất hai nghiệm là $x = 0$ và $x = 1$.'''
                   % (p, tong_pq, q,
                      p, tong_pq, q,
                      p, tong_pq, q, p, tong_pq, q))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{\n' +
               str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
