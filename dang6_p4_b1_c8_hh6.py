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

def bt_dang6_p4_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'K', 'P', 'Q'], 6)
    pA, pB, pC, pM, pN, pK = pts
    d = random.choice(['d', 'a', 'm'])
    noidungcauhoi = (
        'Cho đường thẳng $%s$ và ba điểm phân biệt $%s, %s, %s$ không thẳng hàng cùng không nằm trên $%s$. Biết đường thẳng $%s%s$ song song với $%s$, đồng thời đường thẳng $%s%s$ cắt $%s$ tại điểm $%s$ và đường thẳng $%s%s$ cắt $%s$ tại điểm $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao không tìm được điểm $%s$ thuộc đường thẳng $%s$ sao cho ba điểm $%s, %s, %s$ thẳng hàng.\n'
        '\\item Chứng minh hai giao điểm $%s$ và $%s$ là hai điểm phân biệt trên đường thẳng $%s$.\n'
        '\\end{enumEX}'
    ) % (d, pA, pB, pC, d, pA, pB, d, pA, pC, d, pM, pB, pC, d, pN, pK, d, pA, pB, pK, pM, pN, d)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giả sử tồn tại điểm $%s \\in %s$ sao cho $%s, %s, %s$ thẳng hàng. Khi đó $%s$ phải nằm trên đường thẳng $%s%s$, suy ra $%s$ là điểm chung của hai đường thẳng $%s%s$ và $%s$.\\\\\n'
        'Điều này mâu thuẫn với giả thiết $%s%s // %s$ (hai đường thẳng song song không có điểm chung nào). Vậy không tìm được điểm $%s \\in %s$ để $%s, %s, %s$ thẳng hàng.\n'
        '\\item Ta có $%s \\in %s%s$ và $%s \\in %s%s$. Vì $%s \\notin %s$ và $%s \\in %s$ nên điểm $%s$ khác điểm $%s$.\\\\\n'
        'Giả sử hai điểm $%s$ và $%s$ trùng nhau (tức là $%s$ trùng $%s$).\\\\\n'
        'Khi đó, cả hai đường thẳng $%s%s$ và $%s%s$ đều đi qua hai điểm phân biệt $%s$ và $%s$.\\\\\n'
        'Theo tính chất có một và chỉ một đường thẳng đi qua hai điểm phân biệt, suy ra đường thẳng $%s%s$ trùng với đường thẳng $%s%s$, dẫn tới ba điểm $%s, %s, %s$ thẳng hàng (trái với giả thiết $%s, %s, %s$ không thẳng hàng).\\\\\n'
        'Vậy $%s$ và $%s$ phải là hai điểm phân biệt trên đường thẳng $%s$.\n'
        '\\end{enumEX}'
    ) % (pK, d, pA, pB, pK, pK, pA, pB, pK, pA, pB, d, pA, pB, d, pK, d, pA, pB, pK, pM, pA, pC, pN, pB, pC, pC, d, pM, d, pM, pC, pM, pN, pM, pN, pA, pC, pB, pC, pC, pM, pA, pC, pB, pC, pA, pB, pC, pA, pB, pC, pM, pN, d)
    return _p4_wrap(noidungcauhoi, loigiai)
