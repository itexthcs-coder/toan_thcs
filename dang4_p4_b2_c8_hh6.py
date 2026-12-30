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
def bt_dang4_p4_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q', 'K'], 5)
    pP, pQ, pM, pN, pK = pts
    noidungcauhoi = (
        'Cho hai điểm phân biệt $%s$ và $%s$ nằm trên đường thẳng $xy$. Lấy điểm $%s$ nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$), lấy điểm $%s$ nằm trên tia $%s%s$ sao cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, và lấy điểm $%s$ nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hỏi điểm $%s$ có thuộc tia $%s%s$ hay không? Điểm $%s$ có nằm giữa hai điểm $%s$ và $%s$ hay không? Vì sao?\n'
        '\\item So sánh hai tia $%s%s$ và $%s%s$. Trong ba điểm $%s, %s, %s$, có điểm nào nằm giữa hai điểm $%s$ và $%s$ hay không? Giải thích.\n'
        '\\end{enumEX}'
    ) % (pP, pQ, pM, pP, pQ, pM, pP, pN, pP, pQ, pQ, pP, pN, pK, pQ, pP, pK, pQ, pM, pQ, pP, pP, pM, pQ, pQ, pK, pQ, pN, pM, pN, pK, pP, pQ)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $%s$ nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$) nên điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\\\\\n'
        'Khi đó, theo tính chất tia $%s%s$: tia $%s%s$ xuất phát từ gốc $%s$, đi qua $%s$ và kéo dài mãi về phía kia của $%s$ (tức là đi qua toàn bộ tia đối của tia $%s%s$).\\\\\n'
        'Do đó điểm $%s$ thuộc tia $%s%s$ và điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\item Vì $%s$ nằm giữa $%s$ và $%s$ nên điểm $%s$ nằm trên tia đối của tia $%s%s$.\\\\\n'
        'Mặt khác, $%s$ cũng nằm trên tia đối của tia $%s%s$ ($%s \\ne %s$), suy ra $%s$ và $%s$ cùng nằm trên một tia gốc $%s$ (tia đối của tia $%s%s$).\\\\\n'
        'Vậy hai tia $%s%s$ và $%s%s$ trùng nhau.\\\\\n'
        'Xét vị trí của $%s, %s, %s$ đối với hai điểm $%s, %s$: điểm $%s$ nằm khác phía với $%s$ đối với $%s$ (không nằm giữa $%s, %s$); cả $%s$ và $%s$ đều nằm khác phía với $%s$ đối với $%s$ (không nằm giữa $%s, %s$).\\\\\n'
        'Vậy trong ba điểm $%s, %s, %s$ không có điểm nào nằm giữa hai điểm $%s$ và $%s$.\n'
        '\\end{enumEX}'
    ) % (pM, pP, pQ, pM, pP, pP, pM, pQ, pQ, pP, pQ, pP, pQ, pP, pP, pP, pQ, pM, pQ, pP, pP, pM, pQ, pQ, pP, pN, pN, pQ, pP, pK, pQ, pP, pK, pQ, pN, pK, pQ, pQ, pP, pQ, pK, pQ, pN, pM, pN, pK, pP, pQ, pM, pQ, pP, pP, pQ, pN, pK, pP, pQ, pP, pQ, pM, pN, pK, pP, pQ)
    return _p4_wrap(noidungcauhoi, loigiai)
