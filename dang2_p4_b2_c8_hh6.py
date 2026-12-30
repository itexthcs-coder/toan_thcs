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
def bt_dang2_p4_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 5)
    pA, pB, pC, pD, pE = pts
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.8,0);\n'
        '\\coordinate (C) at (2.0,0);\n'
        '\\coordinate (B) at (3.2,0);\n'
        '\\coordinate (D) at (4.4,0);\n'
        '\\coordinate (E) at (5.6,0);\n'
        '\\draw[line width=1pt] (0,0)--(6.4,0);\n'
        '\\fill (A) circle (1pt) node[below] {$%s$};\n'
        '\\fill (C) circle (1pt) node[below] {$%s$};\n'
        '\\fill (B) circle (1pt) node[below] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below] {$%s$};\n'
        '\\fill (E) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (pA, pC, pB, pD, pE)
    noidungcauhoi = (
        'Cho hai điểm phân biệt $%s$ và $%s$ cùng nằm trên một đường thẳng. Lấy điểm $%s$ nằm giữa hai điểm $%s$ và $%s$; lấy điểm $%s$ sao cho hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$; sau đó lấy điểm $%s$ sao cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vẽ hình và cho biết hai điểm $%s$ và $%s$ có nằm cùng phía đối với điểm $%s$ hay không? Giải thích.\n'
        '\\item Giải thích vì sao hai tia $%s%s$ và $%s%s$ trùng nhau, còn hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, pA, pB, pD, pC, pD, pB, pE, pD, pB, pE, pA, pB, pD, pC, pB, pC, pE, pB, pC, pB, pD)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hình vẽ minh họa thứ tự các điểm:\n%s\n'
        'Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ và $%s$ nằm cùng phía đối với $%s$.\\\\\n'
        'Mặt khác, $%s$ và $%s$ nằm khác phía đối với $%s$ nên $%s$ nằm giữa $%s$ và $%s$.\\\\\n'
        'Do đó theo thứ tự từ trái sang phải ta có $%s, %s, %s, %s$. Suy ra điểm $%s$ và điểm $%s$ cùng nằm về một phía (bên trái trên hình vẽ) đối với điểm $%s$.\\\\\n'
        'Vậy hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$.\n'
        '\\item Vì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm về bên phải $%s$ (khác phía với $%s$ đối với $%s$). Ta cũng có $%s$ nằm giữa $%s$ và $%s$, suy ra năm điểm xếp theo thứ tự là $%s, %s, %s, %s, %s$.\\\\\n'
        'Từ đó, cả hai điểm $%s$ và $%s$ đều nằm cùng phía (bên phải) đối với điểm $%s$, tức là điểm $%s$ nằm trên tia $%s%s$. Vậy hai tia $%s%s$ và $%s%s$ trùng nhau.\\\\\n'
        'Vì điểm $%s$ nằm giữa $%s$ và $%s$ trên một đường thẳng nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\n'
        '\\end{enumEX}'
    ) % (tikz, pC, pA, pB, pA, pC, pB, pC, pD, pB, pB, pC, pD, pA, pC, pB, pD, pA, pB, pD, pA, pB, pD, pB, pC, pD, pD, pB, pC, pB, pD, pB, pE, pA, pC, pB, pD, pE, pB, pE, pC, pE, pC, pB, pC, pB, pC, pE, pB, pC, pD, pB, pC, pB, pD)
    return _p4_wrap(noidungcauhoi, loigiai)
