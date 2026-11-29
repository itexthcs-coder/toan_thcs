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


def bt_dang10_p2_b1_c10_hh8(self):
    # Dạng 10: Tính chiều cao SO và thể tích V khi biết cạnh đáy và cạnh bên
    k = random.choice([1, 2, 3])
    a = 6 * k
    nua_a = 3 * k
    am_he_so = 3 * k
    oa_he_so = 2 * k
    so = 3 * k
    sa_trong_can = 21 * (k ** 2)
    s_day_he_so = 9 * (k ** 2)
    v_he_so = 9 * (k ** 3)

    noidungcauhoi = ('''Cho hình chóp tam giác đều $S.ABC$ có cạnh đáy $AB = %s\\text{ cm}$ và cạnh bên $SA = \\sqrt{%s}\\text{ cm}$. Gọi $O$ là trọng tâm tam giác $ABC$, $M$ là trung điểm $BC$.
\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (2,-1.5);
\\coordinate (C) at (5,0);
\\coordinate (M) at ($(B)!0.5!(C)$);
\\coordinate (N) at ($(A)!0.5!(C)$);
\\coordinate (O) at (intersection of A--M and B--N);
\\coordinate (S) at ($(O)+(0,4.2)$);
\\draw[line width=1pt] (S)--(A) (S)--(B) (S)--(C) (A)--(B)--(C) (S)--(M);
\\draw[line width=1pt, dashed] (A)--(C) (A)--(M) (B)--(N) (S)--(O) (O)--(M);
\\fill (A) circle (1pt) node[left] {$A$};
\\fill (B) circle (1pt) node[below] {$B$};
\\fill (C) circle (1pt) node[right] {$C$};
\\fill (S) circle (1pt) node[above] {$S$};
\\fill (O) circle (1pt) node[below left] {$O$};
\\fill (M) circle (1pt) node[below right] {$M$};
\\end{tikzpicture}
\\end{center}''' % (a, sa_trong_can))

    da1_d = '\\True Độ dài đường cao $AM$ của tam giác đáy bằng $%s\\sqrt{3}\\text{ cm}$' % (am_he_so)
    da1_s = 'Độ dài đường cao $AM$ của tam giác đáy bằng $%s\\sqrt{3}\\text{ cm}$' % (oa_he_so)
    da_1 = random.choice([da1_d, da1_s])
    lg_1 = ('''Trong tam giác đều $ABC$ cạnh $%s\\text{ cm}$, đường cao $AM = \\sqrt{%s^2 - %s^2} = \\sqrt{%s} = %s\\sqrt{3}\\text{ cm}$.''' % (a, a, nua_a, a**2 - nua_a**2, am_he_so))

    da2_d = '\\True Khoảng cách $OA$ từ trọng tâm đáy đến đỉnh $A$ bằng $%s\\sqrt{3}\\text{ cm}$' % (oa_he_so)
    da2_s = 'Khoảng cách $OA$ từ trọng tâm đáy đến đỉnh $A$ bằng $%s\\sqrt{3}\\text{ cm}$' % (k)
    da_2 = random.choice([da2_d, da2_s])
    lg_2 = ('''Vì $O$ là trọng tâm tam giác $ABC$ nên $OA = \\dfrac{2}{3}AM = \\dfrac{2}{3} \\cdot %s\\sqrt{3} = %s\\sqrt{3}\\text{ cm}$.''' % (am_he_so, oa_he_so))

    da3_d = '\\True Chiều cao $SO$ của hình chóp bằng $%s\\text{ cm}$' % (so)
    da3_s = 'Chiều cao $SO$ của hình chóp bằng $%s\\text{ cm}$' % (so + 2)
    da_3 = random.choice([da3_d, da3_s])
    lg_3 = ('''Tam giác $SOA$ vuông tại $O$ nên $SO = \\sqrt{SA^2 - OA^2} = \\sqrt{%s - (%s\\sqrt{3})^2} = \\sqrt{%s - %s} = \\sqrt{%s} = %s\\text{ cm}$.''' % (sa_trong_can, oa_he_so, sa_trong_can, 3 * (oa_he_so ** 2), so ** 2, so))

    da4_d = '\\True Thể tích của hình chóp $S.ABC$ bằng $%s\\sqrt{3}\\text{ cm}^3$' % (v_he_so)
    da4_s = 'Thể tích của hình chóp $S.ABC$ bằng $%s\\sqrt{3}\\text{ cm}^3$' % (3 * v_he_so)
    da_4 = random.choice([da4_d, da4_s])
    lg_4 = ('''Diện tích đáy là $S_{\\text{đáy}} = \\dfrac{1}{2} \\cdot %s \\cdot %s\\sqrt{3} = %s\\sqrt{3}\\text{ cm}^2$. Thể tích hình chóp là $V = \\dfrac{1}{3} \\cdot %s\\sqrt{3} \\cdot %s = %s\\sqrt{3}\\text{ cm}^3$.''' % (a, am_he_so, s_day_he_so, s_day_he_so, so, v_he_so))

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        da_1 = random.choice([da1_d, da1_s])
        da_2 = random.choice([da2_d, da2_s])
        da_3 = random.choice([da3_d, da3_s])
        da_4 = random.choice([da4_d, da4_s])
        answers = [da_1, da_2, da_3, da_4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    list_1 = [da_1, da_2, da_3, da_4]
    list_2 = [lg_1, lg_2, lg_3, lg_4]
    combined = list(zip(list_1, list_2))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
