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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang15_p2_b3_c3_hh7(self):
    # Dạng 15: Lập luận phản chứng dựa trên Tiên đề Euclid
    cfg = random.choice([('a', 'b', 'c', 'K'), ('x', 'y', 'z', 'H'), ('m', 'n', 'd', 'P')])
    a, b, c, K = cfg

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A1) at (0,0);\n'
        '\\coordinate (A2) at (6,0);\n'
        '\\coordinate (B1) at (0,2);\n'
        '\\coordinate (B2) at (6,2);\n'
        '\\coordinate (C1) at (1.5,-0.6);\n'
        '\\coordinate (C2) at (4.5,2.7);\n'
        '\\coordinate (%s) at (intersection of B1--B2 and C1--C2);\n'
        '\\draw[line width=1pt] (A1)--(A2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (B1)--(B2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (C1)--(C2) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (K, a, b, c, K, K)

    noidungcauhoi = (
        'Cho ba đường thẳng phân biệt $%s, %s, %s$ sao cho $%s // %s$. Biết đường thẳng $%s$ cắt đường thẳng $%s$ tại điểm $%s$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (a, b, c, a, b, c, b, K, tikz)
    )

    list_nb_da_1 = [
        '\\True Điểm $%s$ không thể nằm trên đường thẳng $%s$' % (K, a),
        'Điểm $%s$ nằm trên đường thẳng $%s$' % (K, a)
    ]
    loigiai_nb_1 = (
        'Vì $%s // %s$ nên hai đường thẳng $%s$ và $%s$ không có điểm chung. Do điểm $%s$ thuộc đường thẳng $%s$ nên $%s$ không nằm trên đường thẳng $%s$.'
        % (a, b, a, b, K, b, K, a)
    )

    list_th_da_1 = [
        '\\True Nếu giả sử $%s // %s$ thì qua điểm $%s$ có hai đường thẳng phân biệt $%s$ và $%s$ cùng song song với $%s$' % (c, a, K, b, c, a),
        'Nếu giả sử $%s // %s$ thì hai đường thẳng $%s$ và $%s$ trùng nhau' % (c, a, b, c)
    ]
    loigiai_th_1 = (
        'Vì $%s$ cắt $%s$ tại $%s$ nên $%s$ và $%s$ là hai đường thẳng phân biệt cùng đi qua $%s$. Nếu giả sử $%s // %s$ thì qua $%s$ có tới hai đường thẳng phân biệt $%s$ và $%s$ cùng song song với $%s$.'
        % (c, b, K, b, c, K, c, a, K, b, c, a)
    )

    list_vd_da_1 = [
        '\\True Điều giả sử $%s // %s$ mâu thuẫn với tiên đề Euclid' % (c, a),
        'Điều giả sử $%s // %s$ hoàn toàn phù hợp với tiên đề Euclid' % (c, a)
    ]
    loigiai_vd_1 = (
        'Theo tiên đề Euclid, qua điểm $%s$ nằm ngoài đường thẳng $%s$ chỉ có một đường thẳng duy nhất song song với $%s$. Do đó việc có hai đường thẳng phân biệt $%s$ và $%s$ cùng đi qua $%s$ và song song với $%s$ là mâu thuẫn với tiên đề Euclid.'
        % (K, a, a, b, c, K, a)
    )

    list_vdc_da_1 = [
        '\\True Đường thẳng $%s$ bắt buộc phải cắt đường thẳng $%s$' % (c, a),
        'Đường thẳng $%s$ có thể không cắt đường thẳng $%s$' % (c, a)
    ]
    loigiai_vdc_1 = (
        'Vì $%s$ và $%s$ không thể song song (do mâu thuẫn tiên đề Euclid) và cũng không thể trùng nhau (vì $%s$ cắt $%s$) nên đường thẳng $%s$ bắt buộc phải cắt đường thẳng $%s$.'
        % (c, a, c, b, c, a)
    )

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined_nb = list(zip([nb_da_1], [loigiai_nb_1]))
    combined_th = list(zip([th_da_1], [loigiai_th_1]))
    combined_vd = list(zip([vd_da_1], [loigiai_vd_1]))
    combined_vdc = list(zip([vdc_da_1], [loigiai_vdc_1]))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
