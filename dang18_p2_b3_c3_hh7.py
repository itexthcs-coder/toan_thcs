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

def bt_dang18_p2_b3_c3_hh7(self):
    # Dạng 18: Bài toán thí nghiệm đo chu vi Trái Đất của nhà toán học Eratosthenes (Ứng dụng thực tế 3)
    choice_data = random.choice([
        (Decimal('7.2'), 50, 800, 40000),
        (Decimal('7.5'), 48, 800, 38400),
        (Decimal('6.0'), 60, 700, 42000),
        (Decimal('9.0'), 40, 1000, 40000)
    ])
    goc_dec, he_so, kc, chu_vi = choice_data
    goc_str = str(goc_dec).replace('.', ',')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (S) at (3.2,0);\n'
        '\\coordinate (A) at (2.8,1.55);\n'
        '\\coordinate (C) at (3.4,1.88);\n'
        '\\coordinate (N1) at (5.5,0);\n'
        '\\coordinate (N2) at (5.5,1.88);\n'
        '\\draw[line width=1pt] (O)--(S) node[below] {$S$};\n'
        '\\draw[line width=1pt] (O)--(C);\n'
        '\\draw[line width=1pt] (S)--(N1) node[right] {Tia nắng tại $S$};\n'
        '\\draw[line width=1pt] (C)--(N2) node[right] {Tia nắng tại $A$};\n'
        '\\fill (O) circle (1pt) node[left] {$O$};\n'
        '\\fill (S) circle (1pt);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (C) circle (1pt) node[above] {$C$};\n'
        '\\node at (3.95,1.65) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % goc_str

    noidungcauhoi = (
        'Trong thí nghiệm đo chu vi Trái Đất của nhà toán học Eratosthenes, người ta coi các tia nắng Mặt Trời chiếu xuống Trái Đất là các đường thẳng song song. Vào đúng trưa ngày Hạ chí, tại thành phố Syene (điểm $S$), tia nắng chiếu thẳng đứng qua tâm Trái Đất $O$. Cùng lúc đó, tại thành phố Alexandria (điểm $A$, cách $S$ một cung tròn dài $%s\\text{ km}$), một chiếc cột thẳng đứng $AC$ (có đường kéo dài đi qua tâm $O$) tạo với tia nắng Mặt Trời một góc nhọn bằng $%s^\\circ$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (kc, goc_str, tikz)
    )

    list_nb_da_1 = [
        '\\True Tia nắng chiếu thẳng đứng tại $S$ và tia nắng chiếu qua đỉnh cột $C$ tại $A$ là hai đường thẳng song song',
        'Tia nắng chiếu thẳng đứng tại $S$ và tia nắng chiếu qua đỉnh cột $C$ tại $A$ cắt nhau tại tâm $O$'
    ]
    loigiai_nb_1 = (
        'Theo giả thiết của mô hình thí nghiệm, các tia nắng Mặt Trời chiếu xuống Trái Đất được coi là các đường thẳng song song.'
    )

    list_th_da_1 = [
        '\\True Góc nhọn tạo bởi chiếc cột $AC$ với tia nắng tại $C$ và góc ở tâm $\\widehat{SOA}$ là hai góc so le trong',
        'Góc nhọn tạo bởi chiếc cột $AC$ với tia nắng tại $C$ và góc ở tâm $\\widehat{SOA}$ là hai góc đồng vị'
    ]
    loigiai_th_1 = (
        'Hai góc này nằm ở hai phía của đường thẳng $OC$ (đường thẳng chứa cột $AC$ và tâm $O$) và nằm ở miền trong của hai tia nắng song song nên chúng là hai góc so le trong.'
    )

    list_vd_da_1 = [
        '\\True Số đo góc ở tâm Trái Đất $\\widehat{SOA}$ giữa hai thành phố bằng $%s^\\circ$' % goc_str,
        'Số đo góc ở tâm Trái Đất $\\widehat{SOA}$ giữa hai thành phố bằng $%s^\\circ$' % str(goc_dec * 2).replace('.', ',')
    ]
    loigiai_vd_1 = (
        'Vì hai tia nắng song song nên hai góc so le trong bằng nhau, suy ra $\\widehat{SOA} = %s^\\circ$.'
        % goc_str
    )

    list_vdc_da_1 = [
        '\\True Chu vi Trái Đất tính theo số liệu trên bằng $%s\\text{ km}$' % chu_vi,
        'Chu vi Trái Đất tính theo số liệu trên bằng $%s\\text{ km}$' % (chu_vi + 4000)
    ]
    loigiai_vdc_1 = (
        'Ta có $\\dfrac{360^\\circ}{%s^\\circ} = %s$, tức là góc ở tâm $\\widehat{SOA}$ bằng $\\dfrac{1}{%s}$ cả đường tròn. Vậy chu vi Trái Đất gấp $%s$ lần khoảng cách giữa hai thành phố và bằng $%s \\cdot %s = %s\\text{ km}$.'
        % (goc_str, he_so, he_so, he_so, he_so, kc, chu_vi)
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
