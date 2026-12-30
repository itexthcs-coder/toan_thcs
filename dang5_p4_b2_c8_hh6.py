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
def bt_dang5_p4_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pM, pN = pts
    noidungcauhoi = (
        'Cho hai điểm phân biệt $%s$ và $%s$ cùng thuộc đường thẳng $xy$ (với $%s$ nằm về phía $x$, $%s$ nằm về phía $y$). Gọi $\\mathcal{H}_1$ là hình gồm điểm $%s$ và tất cả các điểm thuộc đường thẳng $xy$ nằm khác phía với $%s$ đối với $%s$; gọi $\\mathcal{H}_2$ là hình gồm điểm $%s$ và tất cả các điểm thuộc đường thẳng $xy$ nằm khác phía với $%s$ đối với $%s$.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi hình $\\mathcal{H}_1$ và $\\mathcal{H}_2$ có phải là một tia không? Nếu phải, hãy nêu rõ tên tia (theo $x, y$) và mối quan hệ của chúng với các tia $%s%s$ và $%s%s$.\n'
        '\\item Lấy điểm $%s \\in \\mathcal{H}_1$ ($%s \\ne %s$) và điểm $%s \\in \\mathcal{H}_2$ ($%s \\ne %s$). Giải thích vì sao hai tia $%s%s$ và $%s%s$ là hai tia đối nhau, đồng thời viết tên một tia trùng với tia $%s%s$ và một tia đối của tia $%s%s$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pB, pA, pB, pA, pB, pA, pB, pA, pB, pB, pA, pM, pM, pA, pN, pN, pB, pA, pM, pA, pN, pM, pB, pN, pA)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Điểm $%s$ chia đường thẳng $xy$ thành hai phần: một phần hướng về phía $y$ (chứa điểm $%s$, tạo nên tia $%s%s$), và phần còn lại hướng về phía $x$ gồm tất cả các điểm nằm khác phía với $%s$ đối với $%s$.\\\\\n'
        'Do đó hình $\\mathcal{H}_1$ chính là tia $%sx$ (gốc $%s$), và $\\mathcal{H}_1$ là tia đối của tia $%s%s$.\\\\\n'
        'Tương tự, hình $\\mathcal{H}_2$ chính là tia $%sy$ (gốc $%s$), và $\\mathcal{H}_2$ là tia đối của tia $%s%s$.\n'
        '\\item Vì $%s \\in \\mathcal{H}_1$ ($%s \\ne %s$) nên tia $%s%s$ trùng với tia $%sx$ (là tia đối của tia $%s%s$).\\\\\n'
        'Vì $%s \\in \\mathcal{H}_2$ ($%s \\ne %s$) nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s$ và $%s$ nằm cùng phía đối với $%s$, hay tia $%s%s$ trùng với tia $%s%s$ (và tia $%sy$).\\\\\n'
        'Vì hai tia $%s%s$ và $%s%s$ trùng với hai tia đối nhau $%sx$ và $%s%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.\\\\\n'
        'Theo thứ tự trên đường thẳng $xy$ ta có $%s, %s, %s, %s$:\\\\\n'
        '- Tia trùng với tia $%s%s$ là tia $%s%s$ (hoặc $%s%s$, $%sy$).\\\\\n'
        '- Tia đối của tia $%s%s$ (là tia gốc $%s$ hướng về phía $y$) là tia $%sy$.\n'
        '\\end{enumEX}'
    ) % (pA, pB, pA, pB, pB, pA, pA, pA, pA, pB, pB, pB, pB, pA, pM, pM, pA, pA, pM, pA, pA, pB, pN, pN, pB, pB, pA, pN, pB, pN, pA, pA, pN, pA, pB, pA, pA, pM, pA, pN, pA, pA, pB, pA, pM, pA, pN, pM, pA, pB, pN, pM, pB, pM, pA, pM, pN, pM, pN, pA, pN, pN)
    return _p4_wrap(noidungcauhoi, loigiai)
