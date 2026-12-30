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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang9_p4_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0.6,0.5);\n'
        '\\coordinate (C) at (4.8,0.5);\n'
        '\\coordinate (D) at (2.4,0.5);\n'
        '\\coordinate (A) at (1.9,2.8);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D);\n'
        '\\fill (A) circle (1pt) node[above] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pB, pC, pD)
    noidungcauhoi = (
        'Cho tam giác $%s%s%s$ và điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ (như hình vẽ). Xét tập hợp các tia chứa hai điểm bất kì trong bốn điểm $%s, %s, %s, %s$ (dạng tia $XY$ với $X, Y \\in \\{%s, %s, %s, %s\\}$ và $X \\ne Y$).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Kể tên đầy đủ các tia phân biệt gốc $%s$ và các tia phân biệt gốc $%s$ trong tập hợp nói trên.\n'
        '\\item Trong tất cả các tia phân biệt của tập hợp đó, chỉ ra các cặp tia phân biệt khác gốc nhưng có đúng một điểm chung là điểm $%s$, và giải thích vì sao hai tia $%s%s$ và $%s%s$ không có đúng một điểm chung.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pB, pC, pA, pB, pC, pD, pA, pB, pC, pD, tikz, pA, pD, pD, pB, pC, pC, pB)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong tập hợp các tia đi qua hai trong bốn điểm $%s, %s, %s, %s$:\n'
        '\\begin{itemize}\n'
        '\\item Các tia phân biệt gốc $%s$ gồm $3$ tia: $%s%s, %s%s, %s%s$.\n'
        '\\item Các tia phân biệt gốc $%s$ gồm $3$ tia: $%s%s, %s%s, %s%s$ (vì $%s$ nằm giữa $%s$ và $%s$ nên $%s%s$ và $%s%s$ là hai tia đối nhau).\n'
        '\\end{itemize}\n'
        '\\item Các tia trong tập hợp chứa điểm $%s$ gồm: tia $%s%s$ (gốc $%s$), tia $%s%s$ (tức $%s%s$, gốc $%s$), tia $%s%s$ (tức $%s%s$, gốc $%s$) và ba tia gốc $%s$ là $%s%s, %s%s, %s%s$.\\\\\n'
        'Để hai tia khác gốc có đúng một điểm chung là $%s$, hai tia đó không được nằm trên cùng một đường thẳng (một tia nằm trên đường thẳng $%s%s$, tia còn lại nằm trên đường thẳng $%s%s$).\\\\\n'
        'Các cặp tia thỏa mãn gồm $6$ cặp: $(%s%s, %s%s)$, $(%s%s, %s%s)$, $(%s%s, %s%s)$, $(%s%s, %s%s)$, $(%s%s, %s%s)$ và $(%s%s, %s%s)$.\\\\\n'
        'Hai tia $%s%s$ và $%s%s$ cùng nằm trên đường thẳng $%s%s$ và có chung toàn bộ các điểm nằm giữa $%s$ và $%s$ (cùng với $%s, %s$), tức là có vô số điểm chung, nên không phải hai tia có đúng một điểm chung.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pD, pA, pA, pB, pA, pD, pA, pC, pD, pD, pA, pD, pB, pD, pC, pD, pB, pC, pD, pB, pD, pC, pD, pA, pD, pA, pB, pD, pB, pC, pB, pC, pD, pC, pB, pC, pD, pD, pA, pD, pB, pD, pC, pD, pA, pD, pB, pC, pA, pD, pB, pD, pA, pD, pC, pD, pA, pD, pD, pB, pA, pD, pD, pC, pD, pA, pB, pD, pD, pA, pC, pD, pB, pC, pC, pB, pB, pC, pB, pC, pB, pC)
    return _p4_wrap(noidungcauhoi, loigiai)
