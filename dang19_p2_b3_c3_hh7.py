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

def bt_dang19_p2_b3_c3_hh7(self):
    # Dạng 19: Khúc xạ ánh sáng qua tấm kính hai mặt song song (Ứng dụng thực tế 4)
    g1 = random.choice([42, 45, 48, 52, 55, 60])
    g2 = 90 - g1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (M1) at (0,2.2);\n'
        '\\coordinate (M2) at (6.2,2.2);\n'
        '\\coordinate (N1) at (0,0);\n'
        '\\coordinate (N2) at (6.2,0);\n'
        '\\coordinate (I) at (2.2,2.2);\n'
        '\\coordinate (J) at (3.8,0);\n'
        '\\coordinate (S) at (0.8,3.2);\n'
        '\\coordinate (R) at (5.2,-1.0);\n'
        '\\draw[line width=1pt] (M1)--(M2) node[right] {Mặt trên};\n'
        '\\draw[line width=1pt] (N1)--(N2) node[right] {Mặt dưới};\n'
        '\\draw[line width=1pt] (S)--(I)--(J)--(R);\n'
        '\\draw[line width=1pt, dashed] (2.2,2.9)--(2.2,1.1);\n'
        '\\draw[line width=1pt, dashed] (3.8,1.1)--(3.8,-0.7);\n'
        '\\fill (I) circle (1pt) node[above right] {$I$};\n'
        '\\fill (J) circle (1pt) node[below left] {$J$};\n'
        '\\node at (2.85,1.95) {$%s^\\circ$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % g1

    noidungcauhoi = (
        'Một tia sáng truyền trong không khí chiếu tới mặt trên của một tấm kính phẳng có hai mặt trên và mặt dưới song song với nhau tại điểm $I$. Tia sáng bị khúc xạ đi vào trong kính theo đường thẳng $IJ$ tạo với mặt trên của kính một góc nhọn bằng $%s^\\circ$, sau đó tới mặt dưới của kính tại điểm $J$ rồi ló ra ngoài không khí theo tia $JR$ (như hình vẽ). Xét tính đúng sai của các khẳng định sau:\\\\\n%s'
        % (g1, tikz)
    )

    list_nb_da_1 = [
        '\\True Đường thẳng chứa tia khúc xạ $IJ$ chắc chắn cắt mặt dưới của tấm kính tại điểm $J$',
        'Đường thẳng chứa tia khúc xạ $IJ$ song song với mặt dưới của tấm kính'
    ]
    loigiai_nb_1 = (
        'Vì mặt trên và mặt dưới của tấm kính song song với nhau và đường thẳng chứa tia $IJ$ cắt mặt trên tại $I$ nên nó cũng cắt mặt dưới của tấm kính tại một điểm $J$.'
    )

    list_th_da_1 = [
        '\\True Góc nhọn tạo bởi tia khúc xạ $IJ$ và mặt dưới của tấm kính bằng $%s^\\circ$' % g1,
        'Góc nhọn tạo bởi tia khúc xạ $IJ$ và mặt dưới của tấm kính bằng $%s^\\circ$' % g2
    ]
    loigiai_th_1 = (
        'Vì hai mặt của tấm kính song song với nhau nên góc nhọn tạo bởi $IJ$ với mặt trên và với mặt dưới là hai góc so le trong, do đó bằng nhau và bằng $%s^\\circ$.'
        % g1
    )

    list_vd_da_1 = [
        '\\True Hai đường pháp tuyến (vuông góc với mặt kính) tại điểm tới $I$ và tại điểm ló $J$ song song với nhau',
        'Hai đường pháp tuyến tại điểm tới $I$ và tại điểm ló $J$ cắt nhau'
    ]
    loigiai_vd_1 = (
        'Vì mặt trên song song với mặt dưới nên đường pháp tuyến tại $I$ (vuông góc với mặt trên) cũng vuông góc với mặt dưới. Hai đường pháp tuyến tại $I$ và $J$ là hai đường thẳng phân biệt cùng vuông góc với mặt dưới nên song song với nhau.'
    )

    list_vdc_da_1 = [
        '\\True Góc tạo bởi tia khúc xạ $IJ$ và đường pháp tuyến tại điểm $J$ có số đo bằng $%s^\\circ$' % g2,
        'Góc tạo bởi tia khúc xạ $IJ$ và đường pháp tuyến tại điểm $J$ có số đo bằng $%s^\\circ$' % g1
    ]
    loigiai_vdc_1 = (
        'Vì đường pháp tuyến tại $J$ vuông góc với mặt dưới của tấm kính nên góc tạo bởi tia $IJ$ và đường pháp tuyến tại $J$ bằng $90^\\circ - %s^\\circ = %s^\\circ$.'
        % (g1, g2)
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
