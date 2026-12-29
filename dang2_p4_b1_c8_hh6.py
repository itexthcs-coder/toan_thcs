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
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang2_p4_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'Q', 'E', 'H'], 5)
    pA, pB, pC, pM, pN = pts
    d = random.choice(['d', 'a', 'm', 'x'])
    noidungcauhoi = (
        'Cho ba điểm phân biệt $%s, %s, %s$ cùng thuộc đường thẳng $%s$. Lấy điểm $%s$ không thuộc đường thẳng $%s$ và lấy điểm $%s$ nằm trên đường thẳng $%s%s$ sao cho $%s$ khác $%s$ và $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chứng minh hai đường thẳng $%s%s$ và $%s%s$ trùng nhau, từ đó suy ra điểm $%s$ không thuộc đường thẳng $%s%s$.\n'
        '\\item Chứng minh hai đường thẳng $%s%s$ và $%s$ cắt nhau tại điểm $%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, d, pM, d, pN, pA, pM, pN, pA, pM, pA, pB, pB, pC, pM, pA, pC, pM, pN, d, pA)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì ba điểm phân biệt $%s, %s, %s$ cùng thuộc đường thẳng $%s$, nên đường thẳng đi qua $%s, %s$ chính là đường thẳng $%s$ và đường thẳng đi qua $%s, %s$ cũng chính là đường thẳng $%s$.\\\\\n'
        'Suy ra hai đường thẳng $%s%s$ và $%s%s$ trùng nhau (và cùng trùng với $%s$).\\\\\n'
        'Tương tự, đường thẳng $%s%s$ trùng với đường thẳng $%s$. Mà theo giả thiết $%s \\notin %s$ nên $%s$ không thuộc đường thẳng $%s%s$.\n'
        '\\item Vì điểm $%s$ nằm trên đường thẳng $%s%s$ ($%s \\ne %s$) nên đường thẳng $%s%s$ trùng với đường thẳng $%s%s$.\\\\\n'
        'Vì $%s \\notin %s$ và $%s \\in %s$ nên hai đường thẳng $%s%s$ và $%s$ phân biệt.\\\\\n'
        'Mặt khác, $%s \\in %s%s$ (nên $%s \\in %s%s$) và $%s \\in %s$. Do đó $%s$ là điểm chung duy nhất của hai đường thẳng $%s%s$ và $%s$.\\\\\n'
        'Vậy hai đường thẳng $%s%s$ và $%s$ cắt nhau tại giao điểm $%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pC, d, pA, pB, d, pB, pC, d, pA, pB, pB, pC, d, pA, pC, d, pM, d, pM, pA, pC, pN, pA, pM, pN, pM, pM, pN, pA, pM, pM, d, pA, d, pM, pN, d, pA, pA, pM, pA, pM, pN, pA, d, pA, pM, pN, d, pM, pN, d, pA)
    return _p4_wrap(noidungcauhoi, loigiai)
